"""Checks of forward/score.py without network:  uv run --with pandas --with pytest pytest forward"""
import math
from datetime import datetime

import pandas as pd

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
    assert missing == ["2026-12-04 XYZ"]
    assert math.isclose(out.loc[0, "move_log"], math.log(1.06)) and out.loc[0, "result"] == "inside wide"
    assert out.loc[1, "result"] == "no forecast"
    assert out.loc[0, "close_date"] == "2026-12-11"
    assert score(f, set(), datetime(2026, 12, 11, 12, tzinfo=NY), get).empty  # not due yet


def test_an_unplanned_closure_moves_the_close_date():
    f = pd.DataFrame({"symbol": ["AAPL"], "forecast_from": ["2026-12-04"], "forecast_date": ["2026-12-11"],
                      "typical_halfwidth_log": [0.03], "wide_halfwidth_log": [0.07]})
    days = ["2026-12-04", "2026-12-07", "2026-12-08", "2026-12-10", "2026-12-11", "2026-12-14"]  # closed on Dec 9
    prices = pd.Series([100.0, 1, 1, 1, 1, 101.0], index=days)
    assert score(f, set(), datetime(2026, 12, 12, 9, tzinfo=NY), lambda *a: prices).empty  # Dec 14 not closed yet
    out = score(f, set(), datetime(2026, 12, 14, 18, tzinfo=NY), lambda *a: prices)
    assert out.loc[0, "close_date"] == "2026-12-14" and out.loc[0, "result"] == "inside typical"


def test_a_symbol_listed_twice_is_scored_once():
    f = pd.DataFrame({"symbol": ["NEW", "NEW"], "forecast_from": ["2026-12-04"] * 2, "forecast_date": ["2026-12-11"] * 2,
                      "typical_halfwidth_log": [float("nan")] * 2, "wide_halfwidth_log": [float("nan")] * 2})
    assert len(score(f, set(), datetime(2026, 12, 12, 9, tzinfo=NY), lambda *a: None)) == 1
