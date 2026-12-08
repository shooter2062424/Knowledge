"""
Run turbo / Cohere Nano / Cohere 2B on the long clips; save hypotheses, token timestamps, timing.

Usage: python run_long.py {nano|2b|nano-clean|2b-clean|whisper}  (run inside the venv; reads data/meta.json)
"""
import json
import os
import sys
import time

import torch

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
which = sys.argv[1]
meta = json.load(open("meta.json", encoding="utf-8"))
OUT = "res_long.json"
res = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}


def save() -> None:
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)


if which == "whisper":
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=8)
    for k, v in meta.items():
        if f"{k}|whisper-turbo" in res:
            continue
        t = time.time()
        segs, _ = m.transcribe(f"{k}.wav", language=v["lang"], vad_filter=True, beam_size=5)
        segs = list(segs)
        res[f"{k}|whisper-turbo"] = {"hyp": "".join(s.text for s in segs), "sec": time.time() - t,
                                      "segs": [[s.start, s.end, s.text] for s in segs]}
        print(k, "whisper", round(time.time() - t), flush=True)
        save()
else:
    from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor
    base = which.replace("-clean", "")
    mode = "clean" if which.endswith("-clean") else "verbatim"
    mid = {"nano": "CohereLabs/cohere-transcribe-2.0-nano", "2b": "CohereLabs/cohere-transcribe-2.0"}[base]
    torch.set_num_threads(8)
    p = AutoProcessor.from_pretrained(mid)
    m = AutoModelForSpeechSeq2Seq.from_pretrained(mid, dtype=torch.float32)
    for k, v in meta.items():
        if f"{k}|{which}" in res:
            continue
        t = time.time()
        inp = p.apply_transcription_request(f"{k}.wav", language=v["lang"], transcript_mode=mode).to(m.device, dtype=m.dtype)
        with torch.inference_mode():
            out = m.generate(**inp, return_alignment_logits=True)
        txt = p.decode(out.sequences, skip_special_tokens=True)
        ts = p.align_word_timestamps(txt, out.alignment_logits, inp["attention_mask"], language=v["lang"],
                                     audio_chunk_index=inp["audio_chunk_index"])
        dt = time.time() - t
        chunks = [[c["timestamp"][0], c["timestamp"][1], c["text"]] for c in ts[0]["chunks"]]
        res[f"{k}|{which}"] = {"hyp": ts[0]["text"], "sec": dt, "segs": chunks}
        print(k, which, round(dt), flush=True)
        save()
