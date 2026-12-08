# Cohere Transcribe 2 (Nano / 2B) vs faster-whisper large-v3-turbo

Evaluation of 2026-12-08/09; results in `knowledge/technology/dev-tools/cohere-transcribe-2-nano-vs-whisper-turbo-evaluation.md`.

1. Create a venv and install `requirements.txt` (torch CPU wheel first).
2. Short clips: place audio and manual VTT beside `prep.py`, run `python prep.py`.
3. Long clips: in `data/` (git-ignored) download audio with `yt-dlp -f bestaudio --remote-components ejs:github` and manual subtitles with `--write-subs`, then `python prep_long.py`.
4. `python run_long.py {whisper|nano|nano-clean|2b|2b-clean}`, then `python score_long.py`.

Audio, subtitles and hypotheses are third-party content and are not committed.
The five short clips (about 15 minutes) used the same normalization as `score_long.py`.
