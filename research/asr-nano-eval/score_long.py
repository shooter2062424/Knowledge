"""
Score long-clip results: CER, ASCII-token recall, hallucination loops and speed per model.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

import cn2an
import jiwer
from opencc import OpenCC

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
sys.path.insert(0, "../../../scripts/media")
import whisper_transcribe as wt  # noqa: E402

T2S  = OpenCC("t2s")
RES  = json.load(open("res_long.json", encoding="utf-8"))
META = json.load(open("meta.json", encoding="utf-8"))
MODS = ["whisper-turbo", "nano", "nano-clean", "2b", "2b-clean"]


def norm(text: str) -> str:
    """
    Normalize text for character-level comparison.

    Args:
        text: Raw transcript.

    Returns:
        Lowercase Simplified text, numerals as digits, punctuation and spaces removed.
    """
    text = T2S.convert(text).lower().replace("两", "二")
    try:
        text = cn2an.transform(text, "cn2an")
    except Exception:  # noqa: BLE001
        pass
    return re.sub(r"[^0-9a-z一-鿿]+", "", text)


def ascii_recall(ref: str, hyp: str) -> float | None:
    """
    Fraction of reference ASCII words that appear in the hypothesis (multiset).

    Args:
        ref: Reference text.
        hyp: Hypothesis text.

    Returns:
        Recall in [0, 1], or ``None`` when the reference has no ASCII words.
    """
    words = re.findall(r"[a-z][a-z0-9]+", T2S.convert(ref).lower())
    have  = Counter(re.findall(r"[a-z][a-z0-9]+", T2S.convert(hyp).lower()))
    if not words:
        return None
    hit = 0
    for w in words:
        if have[w] > 0:
            have[w] -= 1
            hit += 1
    return hit / len(words)


def main() -> None:
    """
    Print the score table.

    Args:
        None.
    """
    pooled = {m: [0, 0] for m in MODS}
    pooled_zh = {m: [0, 0] for m in MODS}
    print("clip  label" + "".join(f" | {m:>26}" for m in MODS))
    for k, meta in META.items():
        ref = norm(open(f"{k}.ref.txt", encoding="utf-8").read())
        row = []
        for m in MODS:
            r = RES.get(f"{k}|{m}")
            if not r:
                row.append("n/a")
                continue
            o = jiwer.process_characters(ref, norm(r["hyp"]))
            e = o.substitutions + o.deletions + o.insertions
            rec = ascii_recall(open(f"{k}.ref.txt", encoding="utf-8").read(), r["hyp"])
            loop = wt.detect_hallucination_loop(s[2] for s in r["segs"]) if m == "whisper-turbo" else None
            row.append(f"CER {e / len(ref) * 100:5.2f} en{(rec or 0) * 100:3.0f}% RTF{r['sec'] / meta['dur']:.2f}" + (" LOOP" if loop else ""))
            pooled[m][0] += e
            pooled[m][1] += len(ref)
            if meta["lang"] == "zh":
                pooled_zh[m][0] += e
                pooled_zh[m][1] += len(ref)
        print(f"{k:4} {meta['lang']}" + "".join(f" | {c:>26}" for c in row))
    for name, p in (("zh pooled", pooled_zh), ("all pooled", pooled)):
        print(name + "".join(f" | {p[m][0] / p[m][1] * 100:22.2f}" if p[m][1] else " | n/a" for m in MODS))


if __name__ == "__main__":
    main()
