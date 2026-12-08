#!/usr/bin/env python3
"""
Dual-model transcription with disagreement flagging (faster-whisper turbo + Cohere Nano).

Runs the repo's standard engine (``whisper_transcribe.py``) and a Cohere Transcribe 2
model, aligns the two texts and lists every place where they disagree, with the
time (``[m:ss]`` plus a YouTube link 10 s earlier). Disagreements are the
"suspicious word" candidates that CLAUDE.md asks us to check against screenshots,
descriptions or the user; agreed text is far less likely to be wrong.

The Cohere model needs torch and the transformers main branch, so it runs through
``nano_worker.py`` in a separate virtualenv. Point to that interpreter with
``--nano-python`` or the ``ASR_NANO_PYTHON`` environment variable.

Usage:
    python scripts/media/dual_transcribe.py VIDEO_ID --language zh --outdir out/ \
        --nano-python C:/venvs/asr-nano/Scripts/python.exe
    python scripts/media/dual_transcribe.py talk.wav --language en --model 2b --outdir out/

Outputs in ``--outdir``: ``turbo.txt`` and ``cohere.txt`` (timed transcripts),
``diff.md`` (report) and ``diff.json`` (machine-readable list for an Artifact).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from difflib import SequenceMatcher
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import whisper_transcribe as wt  # noqa: E402

TOKEN_RE    = re.compile(r"[\u4e00-\u9fff]|[a-z0-9]+")
MERGE_GAP   = 4      # merge disagreements separated by at most this many tokens
CONTEXT_TOK = 4      # tokens of context shown on each side
_SHORT_ID   = re.compile(r"(?:youtu\.be/|v=)([A-Za-z0-9_-]{11})|^([A-Za-z0-9_-]{11})$")


class Token(NamedTuple):
    """One normalized token with the time it was spoken."""

    text: str
    time: float


def _normalize(text: str) -> str:
    """
    Lowercase and unify Traditional to Simplified so the two engines compare fairly.

    Args:
        text: Raw transcript text.

    Returns:
        Normalized text (falls back to lowercase if OpenCC is missing).
    """
    text = text.lower()
    try:
        from opencc import OpenCC
        text = OpenCC("t2s").convert(text)
    except ImportError:
        pass
    return text


def tokenize_timed(pieces: list[tuple[float, float, str]]) -> list[Token]:
    """
    Split timed pieces into tokens, spreading each piece's time evenly over its tokens.

    Args:
        pieces: ``(start, end, text)`` tuples, in time order.

    Returns:
        Tokens (one per CJK character or ASCII word) with interpolated times.
    """
    out: list[Token] = []
    for start, end, text in pieces:
        toks = TOKEN_RE.findall(_normalize(text))
        for i, tok in enumerate(toks):
            frac = (i + 0.5) / len(toks)
            out.append(Token(tok, start + (end - start) * frac))
    return out


def _canon(span: str) -> str:
    """
    Canonicalize a short span so numeral style differences are not reported.

    Args:
        span: Joined tokens of one side of a disagreement.

    Returns:
        The span with Chinese numerals converted to digits when ``cn2an`` is available.
    """
    try:
        import cn2an
        return cn2an.transform(span.replace("两", "二"), "cn2an")
    except Exception:  # noqa: BLE001 - optional dependency, any failure means "no change"
        return span


class Disagreement(NamedTuple):
    """One place where the two engines differ."""

    time:   float
    turbo:  str
    cohere: str


def _join(tokens: list[str]) -> str:
    """
    Join tokens for display, keeping spaces only between ASCII words.

    Args:
        tokens: Token strings.

    Returns:
        Display string.
    """
    out = ""
    for tok in tokens:
        if out and tok[0].isascii() and out[-1].isascii():
            out += " "
        out += tok
    return out


def find_disagreements(a: list[Token], b: list[Token]) -> list[Disagreement]:
    """
    Align two token streams and return merged disagreement spans with context.

    Args:
        a: Tokens from the first engine (turbo).
        b: Tokens from the second engine (Cohere).

    Returns:
        Disagreements in time order, numeral-format-only differences removed.
    """
    sm   = SequenceMatcher(None, [t.text for t in a], [t.text for t in b], autojunk=False)
    ops  = [op for op in sm.get_opcodes() if op[0] != "equal"]
    runs: list[list[tuple[str, int, int, int, int]]] = []
    for op in ops:
        if runs and op[1] - runs[-1][-1][2] <= MERGE_GAP:
            runs[-1].append(op)
        else:
            runs.append([op])
    out: list[Disagreement] = []
    for run in runs:
        i1, i2 = run[0][1], run[-1][2]
        j1, j2 = run[0][3], run[-1][4]
        ca, cb = max(0, i1 - CONTEXT_TOK), max(0, j1 - CONTEXT_TOK)
        ta = [t.text for t in a[ca:i2 + CONTEXT_TOK]]
        tb = [t.text for t in b[cb:j2 + CONTEXT_TOK]]
        if _canon("".join(t.text for t in a[i1:i2])) == _canon("".join(t.text for t in b[j1:j2])):
            continue
        when = a[i1].time if i1 < len(a) else (b[j1].time if j1 < len(b) else 0.0)
        out.append(Disagreement(when, _join(ta), _join(tb)))
    return out


def tokens_from_text(text: str, pieces: list[tuple[float, float, str]]) -> list[Token]:
    """
    Tokenize the full model text and map each token to a time via the aligned chunks.

    The aligner may drop words it cannot place, so the chunk list is shorter than
    the text. Token ``i`` of ``N`` is mapped proportionally onto the aligned tokens.

    Args:
        text: Full transcript text from the model.
        pieces: Aligned ``(start, end, text)`` chunks from the model.

    Returns:
        Tokens of the full text with approximate times.
    """
    aligned = tokenize_timed(pieces)
    toks    = TOKEN_RE.findall(_normalize(text))
    if not aligned or not toks:
        return [Token(t, 0.0) for t in toks]
    return [Token(t, aligned[min(len(aligned) - 1, i * len(aligned) // len(toks))].time) for i, t in enumerate(toks)]


def run_cohere(audio: Path, language: str, model: str, python_exe: str) -> tuple[str, list[tuple[float, float, str]]]:
    """
    Run ``nano_worker.py`` in the Cohere virtualenv and read back timed chunks.

    Args:
        audio: Audio file path.
        language: Language code (``zh``, ``en`` ...).
        model: ``nano`` or ``2b``.
        python_exe: Interpreter of the virtualenv that has torch and transformers main.

    Returns:
        The full text and the aligned ``(start, end, text)`` chunks.

    Raises:
        RuntimeError: When the worker exits with a non-zero status.
    """
    worker = Path(__file__).resolve().parent / "nano_worker.py"
    with tempfile.TemporaryDirectory(prefix="dual_") as tmp:
        out = Path(tmp) / "r.json"
        proc = subprocess.run(
            [python_exe, str(worker), str(audio), "--language", language, "--model", model, "--out", str(out)],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"cohere worker failed: {proc.stderr[-800:]}")
        data = json.loads(out.read_text(encoding="utf-8"))
    return data["text"], [(c[0], c[1], c[2]) for c in data["chunks"]]


def _mmss(seconds: float) -> str:
    """
    Format seconds as ``m:ss``.

    Args:
        seconds: Time in seconds.

    Returns:
        Label such as ``12:05``.
    """
    s = int(seconds)
    return f"{s // 60}:{s % 60:02d}"


def render_report(items: list[Disagreement], video_id: str | None, n_tokens: int, loops: dict[str, str | None]) -> str:
    """
    Render the disagreement list as a Markdown report.

    Args:
        items: Disagreements from :func:`find_disagreements`.
        video_id: YouTube id for time links, or ``None`` for local files.
        n_tokens: Token count of the turbo transcript (for the disagreement rate).
        loops: Hallucination-loop findings per engine (``None`` = clean).

    Returns:
        Markdown text.
    """
    lines = ["# Dual-model disagreements", ""]
    lines.append(f"- disagreements: {len(items)} over {n_tokens} tokens ({len(items) / max(n_tokens, 1) * 1000:.1f} per 1000)")
    for name, loop in loops.items():
        lines.append(f"- hallucination loop in {name}: {'**' + loop[:30] + '**' if loop else 'none'}")
    lines += ["", "Check each row against a screenshot or the description; agreed text is unlisted.", "",
              "| time | turbo | cohere |", "|---|---|---|"]
    for it in items:
        label = _mmss(it.time)
        if video_id:
            label = f"[{label}](https://youtu.be/{video_id}?t={max(0, int(it.time) - 10)})"
        lines.append(f"| {label} | {it.turbo} | {it.cohere} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    """
    Command-line entry point.

    Args:
        argv: Argument list; defaults to ``sys.argv[1:]``.

    Returns:
        Process exit code (0 on success).
    """
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="YouTube id/URL or local audio/video file")
    ap.add_argument("--language", default="zh")
    ap.add_argument("--model", choices=["nano", "2b"], default="nano")
    ap.add_argument("--nano-python", default=os.environ.get("ASR_NANO_PYTHON"))
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args(argv)
    if not args.nano_python:
        ap.error("--nano-python or ASR_NANO_PYTHON is required")
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    video_id = None
    if wt.is_youtube_ref(args.source):
        m = _SHORT_ID.search(args.source)
        video_id = (m.group(1) or m.group(2)) if m else None
    tmpdir = Path(tempfile.mkdtemp(prefix="dualsrc_"))
    audio = wt.download_audio(args.source, tmpdir) if video_id else Path(args.source)
    lang = None if args.language == "auto" else args.language
    turbo = [(s.start, s.end, s.text) for s in wt.transcribe(audio, language=lang)]
    cohere_text, cohere = run_cohere(audio, args.language, args.model, args.nano_python)
    (outdir / "turbo.txt").write_text("\n".join(f"[{_mmss(s)}] {t}" for s, _, t in turbo), encoding="utf-8")
    (outdir / "cohere.txt").write_text("\n".join(f"[{_mmss(s)}] {t}" for s, _, t in cohere), encoding="utf-8")
    ta, tb = tokenize_timed(turbo), tokens_from_text(cohere_text, cohere)
    items = find_disagreements(ta, tb)
    loops = {"turbo": wt.detect_hallucination_loop(t for _, _, t in turbo),
             "cohere": wt.detect_hallucination_loop(t for _, _, t in cohere)}
    (outdir / "diff.md").write_text(render_report(items, video_id, len(ta), loops), encoding="utf-8")
    (outdir / "diff.json").write_text(json.dumps([i._asdict() for i in items], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"disagreements {len(items)} / tokens {len(ta)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
