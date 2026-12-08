# Cohere Transcribe 2 Nano vs faster-whisper large-v3-turbo

Benchmark scripts for the 2026-12-08 evaluation (see `knowledge/technology/dev-tools/cohere-transcribe-2-nano-vs-whisper-turbo-evaluation.md`).

1. `python -m venv venv` then install: `torch` (CPU wheel), `transformers[audio]` from git main, `accelerate`, `librosa`, `jiwer`, `faster-whisper`, `av`, `opencc-python-reimplemented`, `cn2an`.
2. Download audio (`yt-dlp -f bestaudio --remote-components ejs:github`) and manual subtitles (`--write-subs`), then `python prep.py`.
3. `python run.py whisper`, `python run.py nano`, `python score.py`.

Audio, subtitles and hypotheses are third-party content and are not committed.
