"""Checks of forward/score.py without network:  uv run --with pandas --with pytest pytest forward"""
import math
import os
import sys
from datetime import datetime

import pandas as pd
import pytest

from score import NY, classify, due, score


def test_classify_ties_count_inside():
    assert classify(0.03, 0.03, 0.07) == "inside typical"
    assert classify(-0.05, 0.03, 0.07) == "inside wide"
    assert classify(-0.07, 0.03, 0.07) == "inside wide"
    assert classify(0.0701, 0.03, 0.07) == "outside"
    assert classify(float("nan"), float("nan"), float("nan")) == "no forecast"


def test_due_waits_for_the_close_of_the_fifth_session():
    assert not due("2026-12-11", datetime(2026, 12, 11, 17, 59, tzinfo=NY))
    assert due("2026-12-11", datetime(2026, 12, 11, 18, 0, tzinfo=NY))


def test_score_skips_done_rows_and_rows_without_prices():
    f = pd.DataFrame({"symbol": ["AAPL", "SPY", "XYZ", "NEW"], "forecast_from": ["2026-12-04"] * 4,
                      "forecast_date": ["2026-12-11"] * 4, "typical_halfwidth_log": [0.03, 0.02, 0.03, float("nan")],
                      "wide_halfwidth_log": [0.07, 0.05, 0.07, float("nan")]})
    days = ["2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-14"]
    prices = {"AAPL": pd.Series([100.0, 1, 1, 1, 1, 106.0, 1], index=days)}

    def get(sym, start, end):
        return prices.get(sym, pd.Series(dtype=float))

    missing = []
    out = score(f, {("2026-12-04", "SPY")}, datetime(2026, 12, 12, 9, tzinfo=NY), get, missing)
    assert out["symbol"].tolist() == ["AAPL", "NEW"]  # SPY already scored, XYZ has no prices yet
    assert missing == ["XYZ from 2026-12-04 to 2026-12-11"]
    assert math.isclose(out.loc[0, "move_log"], math.log(1.06)) and out.loc[0, "result"] == "inside wide"
    assert out.loc[1, "result"] == "no forecast"
    assert out.loc[0, "close_date"] == "2026-12-11"
    assert score(f, set(), datetime(2026, 12, 11, 12, tzinfo=NY), get).empty  # not due yet


def test_an_unplanned_closure_moves_the_close_date(monkeypatch):
    monkeypatch.setattr("score.CLOSED", ["2026-12-09"])
    f = pd.DataFrame({"symbol": ["AAPL"], "forecast_from": ["2026-12-04"], "forecast_date": ["2026-12-11"],
                      "typical_halfwidth_log": [0.03], "wide_halfwidth_log": [0.07]})
    days = ["2026-12-04", "2026-12-07", "2026-12-08", "2026-12-10", "2026-12-11", "2026-12-14"]  # closed on Dec 9
    prices = pd.Series([100.0, 1, 1, 1, 1, 101.0], index=days)
    assert score(f, set(), datetime(2026, 12, 12, 9, tzinfo=NY), lambda *a: prices).empty  # Dec 14 not closed yet
    out = score(f, set(), datetime(2026, 12, 14, 18, tzinfo=NY), lambda *a: prices)
    assert out.loc[0, "close_date"] == "2026-12-14" and out.loc[0, "result"] == "inside typical"


def test_a_closure_counts_only_once_it_is_listed(monkeypatch):
    """9 January 2025, a day of mourning. Missing quotes look the same whether the exchange was closed or the price source has a hole, so the
    week waits until the day is in CLOSED. Then the 5th session is the 13th, and on the weekend before it the row is not due yet: the weekly
    job, which is all or nothing, can write the new week's forecasts."""
    f = pd.DataFrame({"symbol": ["AAPL", "SPY", "YOUNG"], "forecast_from": ["2025-01-03"] * 3, "forecast_date": ["2025-01-10"] * 3,
                      "typical_halfwidth_log": [0.03, 0.03, math.nan], "wide_halfwidth_log": [0.07, 0.07, math.nan]})
    days = ["2025-01-03", "2025-01-06", "2025-01-07", "2025-01-08", "2025-01-10", "2025-01-13"]
    full = pd.Series([100.0, 1, 1, 1, 1, 101.0], index=days)
    saturday, next_saturday = datetime(2025, 1, 11, 2, tzinfo=NY), datetime(2025, 1, 18, 2, tzinfo=NY)
    for now in (saturday, datetime(2025, 1, 13, 6, tzinfo=NY), next_saturday):
        missing = []
        assert score(f, set(), now, lambda *a: full, missing).empty and missing[0].startswith("2025-01-09 for any symbol") and len(missing) == 4
    monkeypatch.setattr("score.CLOSED", ["2025-01-09"])
    missing = []
    assert score(f, set(), saturday, lambda *a: full.iloc[:5], missing).empty and missing == []
    out = score(f, set(), next_saturday, lambda *a: full, missing)
    assert set(out["close_date"]) == {"2025-01-13"} and len(out) == 3 and missing == []


def test_a_session_every_symbol_lacks_is_not_skipped():
    """24 December 2026 closes early and counts. Without its bar the 29th would look like the 5th session."""
    f = pd.DataFrame({"symbol": ["SPY"], "forecast_from": ["2026-12-18"], "forecast_date": ["2026-12-28"],
                      "typical_halfwidth_log": [0.03], "wide_halfwidth_log": [0.07]})
    days = ["2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-28", "2026-12-29"]
    full, now, missing = pd.Series(range(100, 107), index=days, dtype=float), datetime(2027, 1, 2, 2, tzinfo=NY), []
    assert score(f, set(), now, lambda *a: full.drop("2026-12-24"), missing).empty and missing[0].startswith("2026-12-24 for any")
    assert score(f, set(), now, lambda *a: full)["close_on_date"].tolist() == [105.0]


def test_a_retry_after_a_partial_run_still_sees_the_other_symbols():
    """SPY was scored without --strict. AAPL has both ends but no quote for one day in between: SPY's shows that the exchange was open."""
    f = pd.DataFrame({"symbol": ["AAPL", "SPY"], "forecast_from": ["2026-12-04"] * 2, "forecast_date": ["2026-12-11"] * 2,
                      "typical_halfwidth_log": [0.03, 0.02], "wide_halfwidth_log": [0.07, 0.05]})
    days = ["2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11"]
    full = pd.Series([100.0, 1, 1, 1, 1, 101.0], index=days)
    out = score(f, {("2026-12-04", "SPY")}, datetime(2026, 12, 12, 9, tzinfo=NY), lambda sym, *a: full if sym == "SPY" else full.drop("2026-12-08"), missing := [])
    assert out["symbol"].tolist() == ["AAPL"] and out.loc[0, "close_date"] == "2026-12-11" and not missing


def test_a_quote_on_a_holiday_does_not_count():
    """A bar on 25 December, when the exchange is closed, must not make the 25th the 5th session."""
    f = pd.DataFrame({"symbol": ["SPY"], "forecast_from": ["2026-12-18"], "forecast_date": ["2026-12-28"],
                      "typical_halfwidth_log": [0.03], "wide_halfwidth_log": [0.07]})
    days = ["2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-28"]
    out = score(f, set(), datetime(2027, 1, 2, 9, tzinfo=NY), lambda *a: pd.Series(range(100, 107), index=days, dtype=float))
    assert out["close_date"].tolist() == ["2026-12-28"] and out["close_on_date"].tolist() == [106.0]


@pytest.mark.parametrize("quote", [None, float("nan"), 0.0])
def test_one_missing_quote_never_moves_or_invents_a_result(quote):
    f = pd.DataFrame({"symbol": ["AAPL", "SPY"], "forecast_from": ["2026-12-18"] * 2, "forecast_date": ["2026-12-28"] * 2,
                      "typical_halfwidth_log": [0.03] * 2, "wide_halfwidth_log": [0.07] * 2})
    days = ["2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-28", "2026-12-29"]
    spy = pd.Series([100.0, 1, 1, 1, 1, 101.0, 200.0], index=days)
    now = datetime(2027, 1, 2, 9, tzinfo=NY)
    for day, scored in (("2026-12-22", ["AAPL", "SPY"]), ("2026-12-28", ["SPY"]), ("2026-12-18", ["SPY"])):
        aapl = spy.drop(day) if quote is None else spy.where(spy.index != day, quote)
        missing = []
        out = score(f, set(), now, lambda sym, *a: {"AAPL": aapl, "SPY": spy}[sym], missing)
        assert out["symbol"].tolist() == scored and set(out["close_date"]) == {"2026-12-28"}
        assert set(out["result"]) == {"inside typical"}
        assert missing == ([] if "AAPL" in scored else ["AAPL from 2026-12-18 to 2026-12-28"])


def _pair(symbol):
    """A week of `symbol` and SPY that is due, and closes for it."""
    f = pd.DataFrame({"symbol": [symbol, "SPY"], "forecast_from": ["2026-12-18"] * 2, "forecast_date": ["2026-12-28"] * 2,
                      "close": [100.5] * 2, "typical_halfwidth_log": [0.03] * 2, "wide_halfwidth_log": [0.07] * 2})
    days = ["2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-28"]
    return f, pd.Series([100.0, 1, 1, 1, 1, 105.0], index=days), datetime(2027, 1, 2, 9, tzinfo=NY)


def test_a_symbol_no_longer_traded_stops_the_job_only_until_it_is_listed(monkeypatch):
    f, full, now = _pair("GONE")
    prices = {"GONE": full.iloc[:3], "SPY": full}  # last traded on 22 December
    assert score(f, set(), now, lambda s, *a: prices[s], missing := [])["symbol"].tolist() == ["SPY"]
    assert missing == ["GONE from 2026-12-18 to 2026-12-28"]
    monkeypatch.setattr("score.DELISTED", {"GONE": "2026-12-28"})  # traded up to the 5th session: its close is still due
    assert score(f, set(), now, lambda s, *a: prices[s], missing := [])["symbol"].tolist() == ["SPY"] and len(missing) == 1
    for last in ("2026-12-22", ""):  # "": the source has dropped all its prices
        monkeypatch.setattr("score.DELISTED", {"GONE": last})
        assert score(f, set(), now, lambda s, *a: prices[s], missing := [])["symbol"].tolist() == ["SPY"] and missing == []
    # That week is over: later runs do not even ask for its prices, so a hole in them cannot stop the job either.
    assert score(f, {("2026-12-18", "SPY")}, now, lambda *a: pytest.fail("asked for prices"), missing).empty and missing == []
    # A closure is still a closure, and a price the source repeats after the last day is not a result.
    assert score(f, set(), now, lambda *a: full.drop("2026-12-23"), missing).empty and missing[0].startswith("2026-12-23 for any")
    assert score(f, set(), now, lambda *a: full)["symbol"].tolist() == ["SPY"]


def test_after_a_new_ticker_the_old_forecast_is_scored_with_its_prices(monkeypatch):
    f, full, now = _pair("OLD")
    prices = {"NEW": full, "SPY": full}
    monkeypatch.setattr("score.RENAMED", {"OLD": "NEW"})
    out = score(f, set(), now, lambda s, *a: prices[s], missing := [])
    assert out["symbol"].tolist() == ["OLD", "SPY"] and out["result"].tolist() == ["inside wide"] * 2 and missing == []
    prices["NEW"] = full * 2  # another company's prices, after a typo: its row would stay in the record for good
    assert score(f, set(), now, lambda s, *a: prices[s], missing)["symbol"].tolist() == ["SPY"]
    assert missing == ["OLD as NEW from 2026-12-18 to 2026-12-28"]
    # No prices from before the change, or the new one is no longer traded either: no row, and the others go on.
    for prices["NEW"], delisted in ((full.iloc[2:], {"OLD": "2026-12-21"}), (full.iloc[:3], {"NEW": "2026-12-22"})):
        assert len(score(f, set(), now, lambda s, *a: prices[s], missing := [])) == len(missing) == 1
        with monkeypatch.context() as m:
            m.setattr("score.DELISTED", delisted)
            assert score(f, set(), now, lambda s, *a: prices[s], missing := [])["symbol"].tolist() == ["SPY"] and missing == []
    # The old ticker had its own prices up to the 5th session: they count, whatever the new one has.
    prices["OLD"] = full
    monkeypatch.setattr("score.DELISTED", {"OLD": "2026-12-28"})
    assert score(f, set(), now, lambda s, *a: prices[s])["symbol"].tolist() == ["OLD", "SPY"]


def test_a_symbol_listed_twice_is_scored_once():
    f = pd.DataFrame({"symbol": ["NEW", "NEW"], "forecast_from": ["2026-12-04"] * 2, "forecast_date": ["2026-12-11"] * 2,
                      "typical_halfwidth_log": [float("nan")] * 2, "wide_halfwidth_log": [float("nan")] * 2})
    assert len(score(f, set(), datetime(2026, 12, 12, 9, tzinfo=NY), lambda *a: None)) == 1


def _week(path, symbols, extra=None):
    """A forecast file whose rows have no range (scored without prices) and are long due."""
    pd.DataFrame({"symbol": symbols, "forecast_from": "2026-12-04", "forecast_date": "2026-12-11", "close": 1.0,
                  "typical_halfwidth_log": float("nan"), "wide_halfwidth_log": float("nan"), **(extra or {})}
                 ).to_csv(path, index=False)


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """forward/ in tmp_path/forward with an empty v2/ folder; score.py pointed at it."""
    import score as s

    top = tmp_path / "forward"
    (top / "v2").mkdir(parents=True)
    monkeypatch.setattr(s, "HERE", top)
    return s, top


def _run(s, monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["score.py", *args])
    return s.main()


def test_a_folder_scores_only_its_own_record(tree, monkeypatch):
    s, top = tree
    sub = top / "v2"
    _week(top / "2026-12-04.csv", ["SPY"])
    _week(sub / "2026-12-04.csv", ["SPY", "AAPL"])
    assert _run(s, monkeypatch, "--strict", "v2") == 0
    assert not (top / "results.csv").exists()
    got = pd.read_csv(sub / "results.csv")
    assert list(got.columns) == s.COLS and got["symbol"].tolist() == ["SPY", "AAPL"]
    assert set(got["result"]) == {"no forecast"}
    before = (sub / "results.csv").read_bytes()
    assert _run(s, monkeypatch, "v2") == 0  # nothing new: appended rows only, never rewritten
    assert (sub / "results.csv").read_bytes() == before


def test_strict_names_the_symbol_and_the_remedy_and_writes_nothing(tree, monkeypatch, capsys):
    s, top = tree
    f, full, _ = _pair("BRK-B")
    f.to_csv(top / "v2" / "2026-12-18.csv", index=False)  # after a holiday week two weeks are scored together
    f.assign(forecast_from="2026-12-24", forecast_date="2027-01-04").to_csv(top / "v2" / "2026-12-24.csv", index=False)
    full = pd.concat([full, pd.Series(1.0, index=["2026-12-29", "2026-12-30", "2026-12-31", "2027-01-04"])])
    real = s.score
    monkeypatch.setattr(s, "score", lambda f, done, now, missing: real(
        f, done, datetime(2027, 1, 9, 9, tzinfo=NY), lambda sym, *a: full if sym == "SPY" else full.iloc[:0], missing))
    assert _run(s, monkeypatch, "--strict", "v2") == 1
    last = capsys.readouterr().err.splitlines()[-1]  # the weekly job shows this line
    assert "BRK-B from 2026-12-18 to 2026-12-28, BRK-B from 2026-12-24 to 2027-01-04" in last and last.endswith("the steps above DELISTED in score.py")
    assert len("scoring: " + last) <= 200  # longer notifications are cut off
    assert not (top / "v2" / "results.csv").exists()
    monkeypatch.setattr(s, "DELISTED", {"BRK-B": "2026-12-17"})
    for _ in range(2):  # the second run finds nothing left to do
        assert _run(s, monkeypatch, "--strict", "v2") == 0
        assert pd.read_csv(top / "v2" / "results.csv")["symbol"].tolist() == ["SPY", "SPY"]


def test_an_empty_folder_has_nothing_to_score(tree, monkeypatch):
    s, _ = tree
    assert _run(s, monkeypatch, "--strict", "v2") == 0


@pytest.mark.parametrize("args", [[], ["--strict"]])
def test_the_first_record_is_closed(tree, monkeypatch, args):
    s, top = tree
    _week(top / "2026-12-04.csv", ["SPY"])
    with pytest.raises(SystemExit, match="closed on 2026-12-19"):
        _run(s, monkeypatch, *args)
    assert not (top / "results.csv").exists()


@pytest.mark.parametrize("bad", ["nope", "..", ".", "", ".hidden", "a/b", "v2/", "/etc", "x y"])
def test_the_folder_is_one_plain_existing_name(tree, monkeypatch, bad):
    s, top = tree
    (top / "a" / "b").mkdir(parents=True)
    with pytest.raises(SystemExit, match="FOLDER"):
        _run(s, monkeypatch, bad)


def test_two_folders_are_refused(tree, monkeypatch):
    s, _ = tree
    with pytest.raises(SystemExit, match="at most one FOLDER"):
        _run(s, monkeypatch, "v2", "v2")


def test_a_linked_folder_is_refused(tree, tmp_path, monkeypatch):
    s, top = tree
    outside = tmp_path / "outside"
    outside.mkdir()
    _week(outside / "2026-12-04.csv", ["SPY"])
    (top / "linked").symlink_to(outside)
    with pytest.raises(SystemExit, match="links are refused"):
        _run(s, monkeypatch, "linked")
    assert sorted(p.name for p in outside.iterdir()) == ["2026-12-04.csv"]


@pytest.mark.parametrize("what", ["week-link", "results-link", "results-hardlink", "results-dangling", "week-dir", "week-fifo"])
def test_links_and_odd_files_in_the_folder_are_refused_and_nothing_outside_is_touched(tree, tmp_path, monkeypatch, what):
    s, top = tree
    sub, outside = top / "v2", tmp_path / "outside"
    outside.mkdir()
    _week(outside / "2026-12-04.csv", ["SPY"])
    if what == "week-link":
        (sub / "2026-12-04.csv").symlink_to(outside / "2026-12-04.csv")
    elif what == "week-dir":
        (sub / "2026-12-04.csv").mkdir()
    elif what == "week-fifo":
        os.mkfifo(sub / "2026-12-04.csv")
    else:
        _week(sub / "2026-12-04.csv", ["SPY"])
        if what != "results-dangling":
            (outside / "results.csv").write_text(",".join(s.COLS) + "\n")
        if what == "results-hardlink":
            os.link(outside / "results.csv", sub / "results.csv")
        else:
            (sub / "results.csv").symlink_to(outside / "results.csv")
    before = {p.name: p.read_bytes() for p in outside.iterdir()}
    with pytest.raises(SystemExit, match="stopped"):
        _run(s, monkeypatch, "--strict", "v2")
    assert {p.name: p.read_bytes() for p in outside.iterdir()} == before
    assert not (top / "results.csv").exists()
