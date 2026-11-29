"""Property tests for scripts/market/candlestick.py (pure logic only, no network)."""
from __future__ import annotations

import math
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

import pandas as pd
from hypothesis import assume, given, strategies as st

import candlestick as cs

PRICE      = st.floats(min_value=1.0, max_value=1000.0, allow_nan=False)
TICKERS    = st.from_regex(r"[A-Z]{1,5}", fullmatch=True)
SUFFIXES   = st.sampled_from(sorted(cs._SUFFIX_MAP) + [""])
PVALS      = st.lists(st.one_of(st.floats(0, 1), st.just(float("nan"))), max_size=25)


def _frame(prices: list[tuple[float, float]], start: date = date(2026, 1, 5)) -> pd.DataFrame:
    """Build a daily OHLC frame on consecutive weekdays.

    Args:
        prices: ``(open, close)`` pairs, one per session.
        start: First session date.

    Returns:
        DataFrame indexed by ``date`` with ``Open`` and ``Close`` columns.
    """
    days: list[date] = []
    day = start
    while len(days) < len(prices):
        if day.weekday() < 5:
            days.append(day)
        day += timedelta(days=1)
    return pd.DataFrame({"Open": [p[0] for p in prices], "Close": [p[1] for p in prices]}, index=days)


OHLC = st.lists(st.tuples(PRICE, PRICE), min_size=2, max_size=40)


# --- exchange_for / parse_ts / cache path --------------------------------


@given(TICKERS, SUFFIXES)
def test_exchange_for_follows_suffix_and_ignores_case(ticker: str, suffix: str) -> None:
    """The suffix decides the exchange; no suffix means the US market; case never matters."""
    expected = cs.EXCHANGES[cs._SUFFIX_MAP[suffix]] if suffix else cs.EXCHANGES["US"]
    # ``.TWO`` must not be shadowed by the shorter ``.T`` rule.
    assert cs.exchange_for(ticker + suffix) == expected
    assert cs.exchange_for((ticker + suffix).lower()) == expected


@given(st.text(max_size=12))
def test_exchange_for_never_raises(ticker: str) -> None:
    """Any string maps to some known exchange."""
    assert cs.exchange_for(ticker) in cs.EXCHANGES.values()


@given(st.integers(min_value=0, max_value=4_000_000_000))
def test_parse_ts_accepts_epoch_in_all_spellings(epoch: int) -> None:
    """Int, float and numeric-string epochs agree and are timezone-aware UTC."""
    a, b, c = cs.parse_ts(epoch), cs.parse_ts(float(epoch)), cs.parse_ts(str(epoch))
    assert a == b == c
    assert a.tzinfo is not None and a.utcoffset() == timedelta(0)
    assert int(a.timestamp()) == epoch


@given(st.datetimes(min_value=datetime(1990, 1, 1), max_value=datetime(2090, 1, 1)), st.sampled_from(["UTC", "Asia/Taipei", "America/New_York"]))
def test_parse_ts_naive_gets_default_zone_and_aware_is_kept(naive: datetime, zone: str) -> None:
    """Naive datetimes take the default zone; aware ones are returned unchanged."""
    parsed = cs.parse_ts(naive, default_tz=zone)
    assert parsed.tzinfo is not None and parsed.replace(tzinfo=None) == naive
    aware = naive.replace(tzinfo=timezone.utc)
    assert cs.parse_ts(aware, default_tz=zone) == aware


@given(st.datetimes(min_value=datetime(1990, 1, 1), max_value=datetime(2090, 1, 1)))
def test_parse_ts_iso_z_suffix_means_utc(naive: datetime) -> None:
    """An ISO string ending in Z is read as UTC."""
    text = naive.replace(microsecond=0).isoformat() + "Z"
    assert cs.parse_ts(text) == naive.replace(microsecond=0, tzinfo=timezone.utc)


@given(st.text(alphabet="abcXYZ^/_.", min_size=1, max_size=12))
def test_cache_path_is_always_a_safe_file_under_the_cache_dir(ticker: str) -> None:
    """Index carets and slashes never escape the cache directory or break the filename."""
    path = cs._cache_path(ticker)
    assert path.parent == cs.CACHE_DIR
    assert "^" not in path.name and "/" not in path.name
    assert path.name.endswith(".csv")
    assert cs._cache_path(ticker) == path


# --- causality of the entry session ---------------------------------------


@given(OHLC, st.datetimes(min_value=datetime(2026, 1, 1), max_value=datetime(2026, 4, 30)), st.sampled_from(["NVDA", "2330.TW", "0700.HK", "7203.T"]))
def test_next_tradable_session_is_strictly_after_prediction(
    prices: list[tuple[float, float]], when: datetime, ticker: str
) -> None:
    """The chosen session opens after the prediction and is the earliest such session."""
    frame = _frame(prices)
    result = cs.next_tradable_session(ticker, when, df=frame, default_tz="UTC")
    exchange = cs.exchange_for(ticker)
    zone     = ZoneInfo(exchange.tz)
    pred     = cs.parse_ts(when, "UTC").astimezone(zone)

    def opens(day: date) -> datetime:
        """Opening instant of ``day`` on this exchange."""
        return datetime.combine(day, exchange.open_time, tzinfo=zone)

    if result is None:
        assert all(opens(d) <= pred for d in frame.index)
    else:
        assert opens(result) > pred
        assert all(opens(d) <= pred for d in frame.index if d < result)


# --- window returns --------------------------------------------------------


@given(OHLC, st.integers(0, 45), st.data())
def test_window_return_matches_open_to_close_formula(prices: list[tuple[float, float]], horizon: int, data: st.DataObject) -> None:
    """Return is Close[i+h] / Open[i] - 1 with the exit date of that bar, or all None when out of range."""
    frame = _frame(prices)
    i = data.draw(st.integers(0, len(prices) - 1))
    entry_date = frame.index[i]
    entry, ret, exit_day = cs._window_return(frame, entry_date, horizon)
    if i + horizon >= len(prices):
        assert (entry, ret, exit_day) == (None, None, None)
    else:
        assert entry == prices[i][0]
        assert math.isclose(ret, prices[i + horizon][1] / prices[i][0] - 1.0, rel_tol=1e-9, abs_tol=1e-12)
        assert exit_day == frame.index[i + horizon]
        assert ret > -1.0


@given(OHLC, st.integers(1, 5))
def test_window_return_off_calendar_entry_uses_next_session(prices: list[tuple[float, float]], horizon: int) -> None:
    """A weekend entry date is moved to the next listed session."""
    frame = _frame(prices)
    saturday = frame.index[0] + timedelta(days=(5 - frame.index[0].weekday()) % 7 or 7)
    assume(saturday not in frame.index and saturday < frame.index[-1])
    entry, _ret, _exit = cs._window_return(frame, saturday, horizon)
    nxt = [k for k, d in enumerate(frame.index) if d >= saturday][0]
    if nxt + horizon < len(prices):
        assert entry == prices[nxt][0]


@given(OHLC)
def test_bench_return_needs_two_bars_and_matches_formula(prices: list[tuple[float, float]]) -> None:
    """Benchmark return uses the first Open and last Close, and is None for fewer than two bars."""
    frame = _frame(prices)
    first, last = frame.index[0], frame.index[-1]
    result = cs._bench_return_over(frame, first, last)
    assert math.isclose(result, prices[-1][1] / prices[0][0] - 1.0, rel_tol=1e-9, abs_tol=1e-12)
    assert cs._bench_return_over(frame, first, first) is None


# --- statistics ------------------------------------------------------------


@given(st.integers(0, 40), st.data())
def test_binomial_p_value_is_a_probability_and_symmetric(n: int, data: st.DataObject) -> None:
    """For p=0.5 the two-sided p value is in [0, 1] and symmetric in hits."""
    hits = data.draw(st.integers(0, n))
    p = cs._binom_two_sided(hits, n)
    if n == 0:
        assert math.isnan(p)
        return
    assert 0.0 <= p <= 1.0
    assert math.isclose(p, cs._binom_two_sided(n - hits, n), rel_tol=1e-9)
    if hits in (0, n):
        assert math.isclose(p, min(1.0, 2 * 0.5**n), rel_tol=1e-9)
    if n % 2 == 0 and hits == n // 2:
        assert math.isclose(p, 1.0, rel_tol=1e-9)


@given(st.integers(1, 30), st.data())
def test_binomial_p_value_shrinks_away_from_the_centre(n: int, data: st.DataObject) -> None:
    """Hits further from n/2 never give a larger p value."""
    a = data.draw(st.integers(0, n))
    b = data.draw(st.integers(0, n))
    if abs(a - n / 2) >= abs(b - n / 2):
        assert cs._binom_two_sided(a, n) <= cs._binom_two_sided(b, n) + 1e-12


@given(PVALS, st.floats(0.01, 0.5))
def test_bh_output_shape_and_threshold(pvals: list[float], alpha: float) -> None:
    """BH keeps only p values at most alpha, never nan, and returns one flag per input."""
    keep = cs.benjamini_hochberg(pvals, alpha)
    assert len(keep) == len(pvals)
    for p, flag in zip(pvals, keep):
        if flag:
            assert p == p and p <= alpha


@given(PVALS, st.floats(0.01, 0.5))
def test_bh_is_monotone_in_p(pvals: list[float], alpha: float) -> None:
    """If a p value is kept, every smaller p value is kept too."""
    keep = cs.benjamini_hochberg(pvals, alpha)
    kept = [p for p, f in zip(pvals, keep) if f]
    if kept:
        biggest = max(kept)
        assert all(f for p, f in zip(pvals, keep) if p == p and p <= biggest)


@given(PVALS, st.floats(0.01, 0.25), st.floats(0.0, 0.25))
def test_bh_larger_alpha_keeps_a_superset(pvals: list[float], alpha: float, extra: float) -> None:
    """Raising alpha can only add discoveries."""
    low  = cs.benjamini_hochberg(pvals, alpha)
    high = cs.benjamini_hochberg(pvals, alpha + extra)
    assert all(h or not l for l, h in zip(low, high))


@given(st.lists(st.floats(0, 1), min_size=1, max_size=20), st.randoms(use_true_random=False))
def test_bh_ignores_input_order(pvals: list[float], rnd) -> None:
    """Shuffling the inputs keeps the same multiset of kept values."""
    keep = cs.benjamini_hochberg(pvals, 0.10)
    order = list(range(len(pvals)))
    rnd.shuffle(order)
    shuffled = [pvals[i] for i in order]
    keep2 = cs.benjamini_hochberg(shuffled, 0.10)
    assert sorted(p for p, f in zip(pvals, keep) if f) == sorted(p for p, f in zip(shuffled, keep2) if f)


@given(st.integers(1, 20))
def test_bh_all_nan_keeps_nothing(m: int) -> None:
    """Missing p values are never significant."""
    assert cs.benjamini_hochberg([float("nan")] * m) == [False] * m
    assert cs.benjamini_hochberg([]) == []


# --- aggregate -------------------------------------------------------------


def _result(direction: str, excess: float | None, correct: bool = True, error: str | None = None) -> cs.CallResult:
    """Build a ``CallResult`` with a single 21-day horizon.

    Args:
        direction: ``long``, ``short`` or ``flat``.
        excess: Excess return, or ``None`` for a missing value.
        correct: Whether the call was right.
        error: Error text; set to mark the result as failed.

    Returns:
        The populated result.
    """
    return cs.CallResult(
        source="s", ticker="T", at="2026-01-01", direction=direction,
        entry_date="2026-01-02", entry_price=1.0,
        raw_return={"21d": excess}, bench_return={"21d": 0.0},
        excess_return={"21d": excess}, correct={"21d": correct}, error=error,
    )


CALLS = st.lists(
    st.builds(
        _result,
        direction=st.sampled_from(sorted(cs.DIRECTIONS)),
        excess=st.one_of(st.floats(-0.5, 0.5), st.none(), st.just(float("nan"))),
        correct=st.booleans(),
        error=st.one_of(st.none(), st.just("boom")),
    ),
    max_size=25,
)


@given(CALLS)
def test_aggregate_counts_only_usable_rows(results: list[cs.CallResult]) -> None:
    """n counts rows without errors or missing excess; the direction mix adds up to n."""
    out = cs.aggregate(results, bootstrap=50)
    usable = [r for r in results if r.error is None and r.excess_return["21d"] is not None and r.excess_return["21d"] == r.excess_return["21d"]]
    assert out["n"] == len(usable)
    if usable:
        assert sum(out["direction_mix"].values()) == len(usable)
        assert 0.0 <= out["hit_rate"] <= 1.0
        assert out["hits"] == sum(1 for r in usable if r.correct["21d"])
        assert 0.0 <= out["p_binom"] <= 1.0
        low, high = out["ci95"]
        assert low <= high
    else:
        assert out["hit_rate"] is None and out["ci95"] is None


@given(CALLS)
def test_aggregate_is_reproducible_for_a_seed(results: list[cs.CallResult]) -> None:
    """The same inputs and seed give identical statistics."""
    a = cs.aggregate(results, bootstrap=50, seed=7)
    b = cs.aggregate(results, bootstrap=50, seed=7)
    assert repr(a) == repr(b)


@given(st.lists(st.floats(-0.5, 0.5), min_size=1, max_size=20))
def test_aggregate_edge_is_direction_adjusted(excess: list[float]) -> None:
    """All-long edge equals mean excess; all-short edge equals its negation."""
    longs  = cs.aggregate([_result("long", e) for e in excess], bootstrap=20)
    shorts = cs.aggregate([_result("short", e) for e in excess], bootstrap=20)
    mean = sum(excess) / len(excess)
    assert math.isclose(longs["mean_edge"], mean, abs_tol=1e-12)
    assert math.isclose(shorts["mean_edge"], -mean, abs_tol=1e-12)


@given(st.lists(st.floats(-0.5, 0.5), min_size=1, max_size=20))
def test_aggregate_flat_calls_never_gain(excess: list[float]) -> None:
    """A flat call is scored as minus the absolute excess, so its edge is never positive."""
    out = cs.aggregate([_result("flat", e) for e in excess], bootstrap=20)
    assert out["mean_edge"] <= 1e-12


def test_exchange_hours_are_ordered() -> None:
    """Every configured exchange opens before it closes."""
    for exchange in cs.EXCHANGES.values():
        assert isinstance(exchange.open_time, time) and exchange.open_time < exchange.close_time
        ZoneInfo(exchange.tz)
