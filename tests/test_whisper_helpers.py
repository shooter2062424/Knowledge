"""Property tests for the pure helpers in scripts/media/whisper_transcribe.py."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from hypothesis import given, strategies as st

import transcript_tools as tt
import whisper_transcribe as wt


def _mmss(seconds: int) -> str:
    """Format whole seconds as ``m:ss``.

    Args:
        seconds: Non-negative seconds.

    Returns:
        The ``m:ss`` string.
    """
    return f"{seconds // 60}:{seconds % 60:02d}"


@given(st.integers(min_value=0, max_value=100 * 3600))
def test_format_timestamp_matches_transcript_tools(seconds: int) -> None:
    """Whisper and transcript_tools format times identically (the timing rule depends on it)."""
    assert wt.format_timestamp(seconds) == f"[{tt.fmt_time(seconds)}]"


@given(st.floats(min_value=0, max_value=1e5, allow_nan=False))
def test_format_timestamp_truncates_fractions(seconds: float) -> None:
    """Fractional seconds are truncated, never rounded up past the real start."""
    match = re.fullmatch(r"\[(\d+):(\d{2})\]", wt.format_timestamp(seconds))
    assert match is not None
    assert int(match[1]) * 60 + int(match[2]) == int(seconds)


@given(st.integers(0, 5000), st.integers(1, 5000))
def test_parse_clip_plain_seconds_roundtrip(start: int, length: int) -> None:
    """A valid start-end pair parses back unchanged."""
    assert wt._parse_clip(f"{start}-{start + length}") == (float(start), float(start + length))


@given(st.integers(0, 600), st.integers(1, 600))
def test_parse_clip_minute_form_equals_seconds_form(start: int, length: int) -> None:
    """``m:ss`` and plain seconds describe the same clip."""
    end = start + length
    assert wt._parse_clip(f"{_mmss(start)}-{_mmss(end)}") == wt._parse_clip(f"{start}-{end}")


@given(st.integers(0, 5000), st.integers(0, 5000))
def test_parse_clip_rejects_empty_or_reversed_ranges(start: int, back: int) -> None:
    """End must be strictly after start."""
    with pytest.raises(ValueError):
        wt._parse_clip(f"{start}-{max(0, start - back)}")


@given(st.text(alphabet="abcdefghij", min_size=1, max_size=20), st.integers(25, 80))
def test_loop_detected_when_one_line_dominates_tail(line: str, repeats: int) -> None:
    """A line repeated at least the threshold times in the tail is reported."""
    lines = ["intro"] * 3 + [line] * repeats
    assert wt.detect_hallucination_loop(lines) == line


@given(st.lists(st.uuids().map(str), min_size=0, max_size=100, unique=True))
def test_no_loop_when_all_lines_distinct(lines: list[str]) -> None:
    """Distinct lines are never flagged."""
    assert wt.detect_hallucination_loop(lines) is None


@given(st.lists(st.text(max_size=10), max_size=60), st.integers(2, 10))
def test_loop_threshold_is_respected(lines: list[str], threshold: int) -> None:
    """Whatever is returned really repeats at least ``threshold`` times in the tail."""
    result = wt.detect_hallucination_loop(lines, tail_lines=60, threshold=threshold)
    if result is not None:
        tail = [x.strip() for x in lines[-60:] if x.strip()]
        assert tail.count(result) >= threshold


@given(st.from_regex(r"[A-Za-z0-9_-]{11}", fullmatch=True))
def test_eleven_char_ids_are_youtube_refs(video_id: str) -> None:
    """An 11-character id counts as a YouTube reference unless it is a local file."""
    if not Path(video_id).exists():
        assert wt.is_youtube_ref(video_id)


@given(st.from_regex(r"[A-Za-z0-9_-]{11}", fullmatch=True))
def test_known_url_forms_are_youtube_refs(video_id: str) -> None:
    """Both URL spellings are recognised."""
    assert wt.is_youtube_ref(f"https://youtu.be/{video_id}")
    assert wt.is_youtube_ref(f"https://www.youtube.com/watch?v={video_id}")


def test_existing_file_is_not_a_youtube_ref(tmp_path: Path) -> None:
    """A path that exists locally is a file even if it looks like an id."""
    f = tmp_path / "abcdefghijk"
    f.write_text("x")
    assert not wt.is_youtube_ref(str(f))
