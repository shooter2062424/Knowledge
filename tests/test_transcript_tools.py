"""Property tests for scripts/youtube/transcript_tools.py."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from hypothesis import given, strategies as st

import transcript_tools as tt

VIDEO_ID = st.from_regex(r"[A-Za-z0-9_-]{11}", fullmatch=True)
SECONDS  = st.integers(min_value=0, max_value=10 * 3600)
# Cue text without newlines, tags or the timing arrow so VTT parsing stays unambiguous.
CUE_TEXT = st.text(
    alphabet=st.characters(blacklist_characters="<>\n\r-", blacklist_categories=("Cs", "Cc")),
    min_size=1,
    max_size=30,
).map(str.strip).filter(bool)


def _parse_back(text: str) -> int:
    """Invert ``fmt_time`` for a ``m:ss`` string.

    Args:
        text: A string produced by ``fmt_time``.

    Returns:
        The number of seconds it represents.
    """
    minutes, secs = text.split(":")
    return int(minutes) * 60 + int(secs)


@given(SECONDS)
def test_fmt_time_roundtrips(seconds: int) -> None:
    """fmt_time output parses back to the same number of seconds."""
    text = tt.fmt_time(seconds)
    assert re.fullmatch(r"\d+:\d{2}", text)
    assert _parse_back(text) == seconds


@given(SECONDS, SECONDS)
def test_fmt_time_is_monotonic(a: int, b: int) -> None:
    """A later time never formats to an earlier time."""
    if a <= b:
        assert _parse_back(tt.fmt_time(a)) <= _parse_back(tt.fmt_time(b))


@given(VIDEO_ID, SECONDS, st.integers(min_value=0, max_value=60))
def test_video_url_lead_in_never_negative(video_id: str, seconds: int, lead_in: int) -> None:
    """The jump target is the lead-in earlier and is clamped at zero."""
    url = tt.video_url(video_id, seconds, lead_in)
    match = re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})&t=(\d+)s", url)
    assert match is not None
    assert match[1] == video_id
    assert int(match[2]) == max(0, seconds - lead_in)
    assert int(match[2]) <= seconds


@given(st.lists(st.tuples(st.integers(0, 3600), CUE_TEXT), min_size=0, max_size=15))
def test_parse_vtt_has_no_consecutive_duplicates(cues: list[tuple[int, str]]) -> None:
    """parse_vtt drops repeated lines and keeps the original start seconds."""
    ordered = sorted(cues, key=lambda c: c[0])
    blocks = ["WEBVTT"]
    for sec, text in ordered:
        h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
        blocks.append(f"{h:02d}:{m:02d}:{s:02d}.000 --> {h:02d}:{m:02d}:{s:02d}.900\n{text}")
    parsed = tt.parse_vtt("\n\n".join(blocks))

    texts = [t for _, t in parsed]
    assert all(a != b for a, b in zip(texts, texts[1:]))
    assert [s for s, _ in parsed] == sorted(s for s, _ in parsed)
    # Every kept cue exists in the input with the same time.
    assert set(parsed) <= set(ordered)


@given(CUE_TEXT)
def test_parse_vtt_strips_inline_tags(text: str) -> None:
    """Inline ``<c>`` timing tags never survive into the parsed text."""
    vtt = f"WEBVTT\n\n00:00:01.000 --> 00:00:02.000\n<c>{text}</c>"
    assert all("<" not in t and ">" not in t for _, t in tt.parse_vtt(vtt))


@given(rows=st.lists(st.tuples(st.integers(0, 7200), CUE_TEXT), min_size=1, max_size=15), video_id=VIDEO_ID)
def test_find_phrase_times_match_source(
    rows: list[tuple[int, str]], video_id: str, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """Each hit line carries the exact ``[m:ss]`` of the row that matched."""
    path = tmp_path_factory.mktemp("tx") / "t.txt"
    path.write_text("\n".join(f"[{tt.fmt_time(s)}] {t}" for s, t in rows), encoding="utf-8")
    target = rows[0][1]

    out = tt.find_phrase(str(path), re.escape(target), video_id=video_id, context=0)
    hits = [ln for ln in out if ln.startswith("==")]
    expected = [(tt.fmt_time(s), t) for s, t in rows if re.search(re.escape(target), t, re.I)]
    assert len(hits) == len(expected)
    for line, (stamp, text) in zip(hits, expected):
        assert line.startswith(f"== [{stamp}] {text}")
        sec = _parse_back(stamp)
        assert f"&t={max(0, sec - tt.LEAD_IN_SECONDS)}s" in line


@given(text=st.text(alphabet="abc xyz\n", max_size=60))
def test_find_phrase_refuses_files_without_timestamps(text: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """A transcript with no [m:ss] markers raises instead of guessing times."""
    path: Path = tmp_path_factory.mktemp("tx") / "t.txt"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError):
        tt.find_phrase(str(path), "a")
