"""Property tests for scripts/youtube/collect_channel.py and discover_channels.py."""
from __future__ import annotations

import re
from datetime import date, timedelta

import pytest
from hypothesis import given, strategies as st

import collect_channel as cc
import discover_channels as dc

DAYS  = st.dates(min_value=date(1971, 1, 1), max_value=date(2099, 12, 31))
CUES  = st.text(
    alphabet=st.characters(blacklist_characters="<>\n\r", blacklist_categories=("Cs", "Cc")),
    min_size=1,
    max_size=25,
).map(str.strip).filter(lambda t: bool(t) and not t.isdigit() and not t.startswith(("Kind:", "Language:", "NOTE")))


@given(DAYS)
def test_epoch_of_is_midnight_utc(day: date) -> None:
    """epoch_of lands exactly on a UTC midnight and round-trips to the same date."""
    epoch = cc.epoch_of(day.isoformat())
    assert epoch % 86400 == 0
    assert date.fromtimestamp(0) is not None  # sanity: platform epoch works
    assert (date(1970, 1, 1) + timedelta(days=epoch // 86400)) == day


@given(DAYS, st.integers(min_value=1, max_value=400))
def test_epoch_of_is_strictly_increasing(day: date, gap: int) -> None:
    """Later dates always give larger epochs, one day apart per calendar day."""
    later = day + timedelta(days=gap)
    assert cc.epoch_of(later.isoformat()) - cc.epoch_of(day.isoformat()) == gap * 86400


@given(st.text(alphabet="abcxyz/ ", min_size=1, max_size=12))
def test_epoch_of_rejects_malformed_dates(text: str) -> None:
    """Anything that is not YYYY-MM-DD raises ValueError."""
    with pytest.raises(ValueError):
        cc.epoch_of(text)


def _build_vtt(cues: list[str]) -> str:
    """Render cue texts as a minimal VTT file.

    Args:
        cues: Cue texts in order.

    Returns:
        The VTT file content.
    """
    parts = ["WEBVTT", "Kind: captions", "Language: zh"]
    for i, text in enumerate(cues):
        parts.append(f"00:00:{i % 60:02d}.000 --> 00:00:{i % 60:02d}.900\n<c>{text}</c>")
    return "\n\n".join(parts)


@given(st.lists(CUES, max_size=20))
def test_vtt_to_text_output_is_clean(cues: list[str]) -> None:
    """Output has no timing lines, header lines, markup, blanks or adjacent repeats."""
    out = cc.vtt_to_text(_build_vtt(cues))
    lines = out.split("\n") if out else []
    for line in lines:
        assert line.strip() == line and line
        assert "<" not in line and "-->" not in line
        assert not line.startswith(("WEBVTT", "Kind:", "Language:"))
    assert all(a != b for a, b in zip(lines, lines[1:]))


@given(st.lists(CUES, max_size=20))
def test_vtt_to_text_only_uses_input_text(cues: list[str]) -> None:
    """No text is invented: every output line comes from a cue."""
    out = cc.vtt_to_text(_build_vtt(cues))
    allowed = set(cues)
    assert all(line in allowed for line in (out.split("\n") if out else []))


@given(st.text(alphabet="abcdefghij_-0123456789", min_size=1, max_size=15))
def test_to_url_handles_are_expanded_and_urls_untouched(handle: str) -> None:
    """Handles gain the YouTube prefix, full URLs pass through, and the call is idempotent."""
    url = dc._to_url("@" + handle)
    assert url == f"https://www.youtube.com/@{handle}"
    assert dc._to_url(url) == url
    full = "https://example.com/" + handle
    assert dc._to_url(full) == full


VERDICTS = {"ERROR", "SKIP members-only", "SKIP too-short/clips", "SKIP livestream", "SKIP no-data", "KEEP", "KEEP (whisper needed)"}

STATS = st.fixed_dictionaries(
    {},
    optional={
        "error":          st.one_of(st.none(), st.text(min_size=1, max_size=5)),
        "members_rate":   st.one_of(st.none(), st.floats(0, 1), st.just(0.5)),
        "median_len_min": st.one_of(st.none(), st.floats(0, 300), st.sampled_from([4.0, 90.0])),
        "caption_rate":   st.one_of(st.none(), st.floats(0, 1), st.just(0.5)),
    },
)


@given(STATS)
def test_verdict_is_always_a_known_label(stats: dict) -> None:
    """verdict never returns anything outside its documented labels."""
    assert dc.verdict(stats) in VERDICTS


@given(STATS)
def test_verdict_priority_order(stats: dict) -> None:
    """Errors win over members-only, which wins over length rules."""
    result = dc.verdict(stats)
    if stats.get("error"):
        assert result == "ERROR"
    elif (stats.get("members_rate") or 0) >= 0.5:
        assert result == "SKIP members-only"
    elif (stats.get("median_len_min") or 0) < 4:
        assert result == "SKIP too-short/clips"
    elif (stats.get("median_len_min") or 0) > 90:
        assert result == "SKIP livestream"
    elif stats.get("caption_rate") is None:
        assert result == "SKIP no-data"
    else:
        assert result == ("KEEP" if stats["caption_rate"] >= 0.5 else "KEEP (whisper needed)")


@given(st.floats(0, 1), st.floats(4, 90))
def test_verdict_keep_depends_on_caption_rate(rate: float, length: float) -> None:
    """A usable channel is KEEP only when captions are common enough."""
    result = dc.verdict({"members_rate": 0.0, "median_len_min": length, "caption_rate": rate})
    assert result == ("KEEP" if rate >= 0.5 else "KEEP (whisper needed)")
    assert re.match(r"KEEP", result)
