"""
Cut 16 kHz mono wav clips and matching reference text from audio + manual VTT.

Usage: place <id>.webm audio and manual subtitle VTT beside this script, then run
``python prep.py``. Raw audio, subtitles and outputs are third-party content and are
not committed (see research/ rules in CLAUDE.md).
"""
import json
import re
import wave

import av
import numpy as np


def parse_vtt(path: str) -> list[tuple[float, float, str]]:
    """
    Parse a WebVTT file into cues.

    Args:
        path: Path to the VTT file.

    Returns:
        A list of ``(start, end, text)`` tuples in seconds.
    """
    cues = []
    text = open(path, encoding="utf-8").read().replace("\r", "")
    for blk in text.split("\n\n"):
        m = re.search(r"(\d+):(\d\d):(\d\d)\.(\d+) --> (\d+):(\d\d):(\d\d)\.(\d+)", blk)
        if not m:
            continue
        g = list(map(int, m.groups()))
        s = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        lines = [ln for ln in blk.split("\n")[1:] if "-->" not in ln and ln.strip()]
        t = re.sub(r"<[^>]+>", "", " ".join(lines)).strip()
        if t:
            cues.append((s, e, t))
    return cues


def cut(audio: str, start: float, end: float, out: str) -> None:
    """
    Decode audio, resample to 16 kHz mono and write a time window as wav.

    Args:
        audio: Input audio file.
        start: Window start in seconds.
        end: Window end in seconds.
        out: Output wav path.
    """
    c = av.open(audio)
    rs = av.AudioResampler(format="s16", layout="mono", rate=16000)
    buf = []
    for fr in c.decode(audio=0):
        for o in rs.resample(fr):
            buf.append(o.to_ndarray().reshape(-1))
    a = np.concatenate(buf)[int(start * 16000):int(end * 16000)]
    with wave.open(out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(16000)
        w.writeframes(a.tobytes())


# (clip id, audio, manual VTT, window start s, window end s, language)
JOBS = [
    ("Z1", "nWowfXJ_Djw.webm", "nWow.zh-Hans.vtt", 60, 240, "zh"),
    ("Z2", "83aNKCoaBOQ.webm", "s_83aNKCoaBOQ.zh-Hans.vtt", 60, 240, "zh"),
    ("Z3", "BXao4E2dhgY.webm", "s_BXao4E2dhgY.zh-Hans.vtt", 30, 210, "zh"),
    ("E1", "qp0HIF3SfI4.webm", "ted.en.vtt", 20, 200, "en"),
    ("E2", "qp0HIF3SfI4.webm", "ted.en.vtt", 600, 780, "en"),
]

if __name__ == "__main__":
    meta = {}
    for k, a, v, s0, e0, lang in JOBS:
        sel = [c for c in parse_vtt(v) if c[0] >= s0 and c[1] <= e0]
        s, e = sel[0][0], sel[-1][1]
        cut(a, s, e, f"{k}.wav")
        open(f"{k}.ref.txt", "w", encoding="utf-8").write(" ".join(c[2] for c in sel))
        meta[k] = {"lang": lang, "start": s, "end": e, "dur": e - s, "cues": len(sel)}
    json.dump(meta, open("meta.json", "w"))
