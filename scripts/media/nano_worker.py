#!/usr/bin/env python3
"""
Cohere Transcribe 2 worker with token timestamps (runs inside the separate venv).

The main repo environment cannot import the Cohere model (it needs torch and the
transformers main branch), so ``dual_transcribe.py`` calls this file with the
interpreter of a dedicated virtualenv and reads the JSON it writes.

Usage:
    <venv>/python nano_worker.py audio.wav --language zh --model nano --out out.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

MODELS = {
    "nano": "CohereLabs/cohere-transcribe-2.0-nano",
    "2b":   "CohereLabs/cohere-transcribe-2.0",
}


def transcribe(audio: str, language: str | None, model_key: str, threads: int, mode: str) -> dict:
    """
    Transcribe one audio file and return text plus token-level timestamps.

    Args:
        audio: Path to an audio file (16 kHz mono wav is the safest input).
        language: Language code such as ``zh`` or ``en``; ``None`` auto-detects.
        model_key: ``nano`` (450M) or ``2b`` (full Transcribe 2).
        threads: Number of CPU threads for torch.
        mode: ``clean`` (drop fillers and repetitions) or ``verbatim``.

    Returns:
        A dict with ``text`` and ``chunks`` (a list of ``[start, end, text]``).
    """
    import torch
    from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

    torch.set_num_threads(threads)
    model_id  = MODELS[model_key]
    processor = AutoProcessor.from_pretrained(model_id)
    model     = AutoModelForSpeechSeq2Seq.from_pretrained(model_id, dtype=torch.float32)
    inputs    = processor.apply_transcription_request(audio, language=language, transcript_mode=mode)
    inputs    = inputs.to(model.device, dtype=model.dtype)
    with torch.inference_mode():
        out = model.generate(**inputs, return_alignment_logits=True)
    text = processor.decode(out.sequences, skip_special_tokens=True)
    ts   = processor.align_word_timestamps(
        text, out.alignment_logits, inputs["attention_mask"],
        language=language, audio_chunk_index=inputs["audio_chunk_index"],
    )
    chunks = [[c["timestamp"][0], c["timestamp"][1], c["text"]] for c in ts[0]["chunks"]]
    return {"text": ts[0]["text"], "chunks": chunks}


def main(argv: list[str] | None = None) -> int:
    """
    Command-line entry point.

    Args:
        argv: Argument list; defaults to ``sys.argv[1:]``.

    Returns:
        Process exit code (0 on success).
    """
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("audio")
    ap.add_argument("--language", default="zh")
    ap.add_argument("--model", choices=sorted(MODELS), default="nano")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--mode", choices=["clean", "verbatim"], default="clean")
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    lang = None if args.language == "auto" else args.language
    result = transcribe(args.audio, lang, args.model, args.threads, args.mode)
    Path(args.out).write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    print(f"chunks {len(result['chunks'])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
