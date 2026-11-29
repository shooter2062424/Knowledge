"""Property tests for scripts/market/tw_stock_lookup.py (offline: no network, no cache files)."""
from __future__ import annotations

import pytest
from hypothesis import given, strategies as st

import tw_stock_lookup as tw

HANZI  = st.text(alphabet=st.sampled_from(list("台積電聯發科華晶鴻海大立光長榮陽明")), min_size=1, max_size=6)
CODES  = st.from_regex(r"[0-9]{4}", fullmatch=True)


def _stock(code: str, name: str) -> dict[str, str]:
    """Build a stock record in the shape the loader returns.

    Args:
        code: Ticker code.
        name: Chinese company name.

    Returns:
        Dict with code, name, market and industry.
    """
    return {"code": code, "name": name, "market": "上市", "industry": "電子"}


@given(HANZI)
def test_toneless_has_one_syllable_per_character(name: str) -> None:
    """Each hanzi yields exactly one lowercase, tone-free syllable and the call is deterministic."""
    result = tw.toneless(name)
    syllables = result.split(" ")
    assert len(syllables) == len(name)
    assert result == tw.toneless(name)
    assert all(s.isascii() and s == s.lower() and not any(c.isdigit() for c in s) for s in syllables)


@given(HANZI, HANZI)
def test_toneless_concatenation(a: str, b: str) -> None:
    """Pinyin of a concatenation is the concatenation of the pinyin."""
    assert tw.toneless(a + b) == f"{tw.toneless(a)} {tw.toneless(b)}"


@given(rows=st.lists(st.tuples(CODES, HANZI), min_size=1, max_size=8, unique_by=lambda t: t[0]), data=st.data())
def test_query_by_code_reports_that_stock_and_stops(rows: list[tuple[str, str]], data: st.DataObject, capsys: pytest.CaptureFixture[str]) -> None:
    """A term equal to a stock code prints the code hit and no fuzzy ranking."""
    stocks = [_stock(c, n) for c, n in rows]
    code, name = data.draw(st.sampled_from(rows))
    tw.query(code, stocks, aliases=[])
    out = capsys.readouterr().out
    assert f"[代號] {code} {name}" in out
    assert "同音" not in out


@given(rows=st.lists(st.tuples(CODES, HANZI), min_size=1, max_size=8, unique_by=lambda t: t[0]), data=st.data())
def test_query_by_exact_name_reports_every_same_name(rows: list[tuple[str, str]], data: st.DataObject, capsys: pytest.CaptureFixture[str]) -> None:
    """An exact name match is listed and the fuzzy ranking is skipped."""
    stocks = [_stock(c, n) for c, n in rows]
    code, name = data.draw(st.sampled_from(rows))
    tw.query(name, stocks, aliases=[])
    out = capsys.readouterr().out
    assert f"[名稱相符] {code} {name}" in out
    assert out.count("[名稱相符]") == sum(1 for _, n in rows if n == name)


@given(rows=st.lists(st.tuples(CODES, HANZI), min_size=1, max_size=12, unique_by=lambda t: t[0]), term=HANZI, top=st.integers(1, 5))
def test_query_fuzzy_ranking_is_bounded_and_sorted(rows: list[tuple[str, str]], term: str, top: int, capsys: pytest.CaptureFixture[str]) -> None:
    """Fuzzy output lists at most ``top`` stocks, best first, and homophones outrank other matches."""
    stocks = [_stock(c, n) for c, n in rows]
    if any(n == term or c == term for c, n in rows):
        return  # exact paths are covered by other tests
    tw.query(term, stocks, aliases=[], top=top)
    lines = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("  [")]
    assert len(lines) == min(top, len(rows))

    def score(line: str) -> float:
        """Numeric score printed in the tag of a ranking line."""
        tag = line[3:line.index("]")]
        return 2.0 if tag == "同音" else float(tag)

    scores = [score(ln) for ln in lines]
    assert scores == sorted(scores, reverse=True)
    homophones = sum(1 for _, n in rows if tw.toneless(n) == tw.toneless(term))
    assert sum(1 for s in scores if s == 2.0) <= homophones


@given(term=HANZI, code=CODES, name=HANZI)
def test_query_lists_confirmed_alias(term: str, code: str, name: str, capsys: pytest.CaptureFixture[str]) -> None:
    """A confirmed alias row is echoed with its correct name and code."""
    alias = {"字幕寫法": term, "正確名稱": name, "代號": code, "確認方式": "使用者確認", "日期": "2026-10-27"}
    tw.query(term, [_stock("9999", "不相干")], aliases=[alias])
    assert f"[別名表] {term} → {name} {code}" in capsys.readouterr().out
