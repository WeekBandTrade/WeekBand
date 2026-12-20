"""Checks of forward/forecast.py and of the closed first record, without network:
uv run --with pandas --with pytest pytest forward"""
import hashlib
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import forecast as f
from score import DELISTED, RENAMED, classify

HERE = Path(__file__).resolve().parent
FROZEN = {  # the first record as it stood when it was closed on 2026-12-19
    "2026-12-04.csv": "0fc824cd04f5b4781d0954760327f8d2277d92ab7c19e2e8b5ca02077d536065",
    "2026-12-11.csv": "47d0772f0c512b623bf44a8223486aa4fa9ae48a960c247346e9382d0a3569ad",
    "2026-12-18.csv": "094f898ef551bf0d755776b6bc6729b8f9ab3fefa6bc51a15860f96fe08e5bbf",
    "results.csv": "f9e1bdd0bf953f0f2492fca4faf354c57883bd712feebbfab5aa41950141b9e7",
}


def bars(n=700, seed=1, end="2026-12-18"):
    r = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(r.normal(0, 0.015, n)))
    open_ = close * np.exp(r.normal(0, 0.006, n))
    high, low = np.maximum(open_, close) * np.exp(r.uniform(0, 0.01, n)), np.minimum(open_, close) * np.exp(-r.uniform(0, 0.01, n))
    return pd.DataFrame({"open": open_, "high": high, "low": low, "close": close}, index=pd.bdate_range(end=end, periods=n))


def ny(s):
    return pd.Timestamp(s, tz="America/New_York")


def test_the_first_record_is_byte_for_byte_unchanged():
    assert {n: hashlib.sha256((HERE / n).read_bytes()).hexdigest() for n in FROZEN} == FROZEN
    weeks = {p.name for p in HERE.glob("[0-9]*.csv")}
    assert weeks == {n for n in FROZEN if n[0] == "2"}  # no week is added to it either


def test_the_list_changes_only_by_what_score_py_lists():
    first, now = (pd.read_csv(HERE / n, comment="#")["symbol"].tolist() for n in ("v2/2026-12-18.csv", "symbols.csv"))
    assert len(first) == 23 and now == [s for s in (RENAMED.get(s, s) for s in first) if s not in DELISTED]


def test_the_first_record_was_scored_against_its_own_ranges():
    done = pd.read_csv(HERE / "results.csv")
    for r in done.itertuples():
        own = pd.read_csv(HERE / f"{r.forecast_from}.csv").set_index("symbol").loc[r.symbol]
        move = math.log(r.close_on_date / r.close_from)
        assert classify(move, own["typical_halfwidth_log"], own["wide_halfwidth_log"]) == r.result


@pytest.mark.parametrize("now", ["2026-12-18 18:00", "2026-12-19 12:00", "2026-12-21 09:29"])
def test_the_week_between_two_weeks(now):
    assert f.plan(ny(now)) == ("2026-12-18", "2026-12-28")  # Christmas is not a session


def test_holiday_weeks():
    assert f.plan(ny("2026-12-24 18:00")) == ("2026-12-24", "2027-01-04")  # the Thursday ends the week; New Year's Day
    assert f.plan(ny("2027-01-02 10:00")) == ("2026-12-31", "2027-01-08")
    assert f.plan(ny("2027-01-18 12:00")) == ("2027-01-15", "2027-01-25")  # Monday holiday: the week opens on Tuesday


@pytest.mark.parametrize("now,why", [("2026-12-18 17:59", "not ended"), ("2026-12-16 20:00", "not ended"),
                                     ("2026-12-21 09:30", "too late"), ("2026-12-21 17:00", "too late"),
                                     ("2026-12-21 18:00", "not ended")])
def test_nothing_is_written_once_the_week_has_started(now, why):
    with pytest.raises(SystemExit, match=why):
        f.plan(ny(now))


def test_a_forecast_uses_nothing_after_its_own_close():
    d = bars()
    known = f.rows("2026-12-18", "2026-12-28", {"X": d})
    later = bars(8, seed=9, end="2026-12-30") * 50  # the forecast's own week, with absurd prices
    both = pd.concat([d, later[later.index > "2026-12-18"]])
    assert len(both) > len(d)
    pd.testing.assert_frame_equal(f.rows("2026-12-18", "2026-12-28", {"X": both}), known)
    shifted = d.copy()
    shifted.iloc[-1] *= 1.05  # the last known bar does count, so the check above can fail
    assert f.rows("2026-12-18", "2026-12-28", {"X": shifted})["typical_halfwidth_log"][0] != known["typical_halfwidth_log"][0]


def test_half_widths_against_a_plain_loop():
    d = bars(620, seed=3)
    o, h, lo, c = (d[k].tolist() for k in ("open", "high", "low", "close"))
    var = [None] + [1e4 * max(math.log(o[i] / c[i - 1]) ** 2 + max(0.5 * math.log(h[i] / lo[i]) ** 2
                    - (2 * math.log(2) - 1) * math.log(c[i] / o[i]) ** 2, 0), 0.01**2 / 252) for i in range(1, len(c))]
    move = {i: math.sqrt(math.exp(0.001 + 0.235 * math.log(var[i]) + 0.363 * math.log(sum(var[i - 4:i + 1]) / 5)
                                  + 0.334 * math.log(sum(var[i - 21:i + 1]) / 22)) / 1e4) * math.sqrt(5) for i in range(22, len(c))}
    z = sorted(abs(math.log(c[i] / c[i - 5])) / move[i - 5] for i in range(len(c) - 500, len(c)))
    for p, got in zip((0.6826894921, 0.9544997361), f.halfwidths(d)):
        k = p * 499
        want = (z[int(k)] + (k - int(k)) * (z[int(k) + 1] - z[int(k)])) * move[len(c) - 1]
        assert math.isclose(got, want, rel_tol=1e-8)


def test_500_windows_are_needed():
    assert all(math.isnan(x) for x in f.halfwidths(bars(526)))  # 22 + 5 + 500 bars after the first
    assert all(math.isfinite(x) for x in f.halfwidths(bars(527)))


def test_a_missing_last_bar_is_no_forecast_file():
    with pytest.raises(ValueError, match="no 2026-12-18 bar for X"):
        f.rows("2026-12-18", "2026-12-28", {"X": bars(end="2026-12-17")})


def test_an_existing_week_is_never_rewritten(tmp_path, monkeypatch):
    (tmp_path / "v2").mkdir()
    (tmp_path / "v2" / "2026-12-18.csv").write_text("published")
    monkeypatch.setattr(f, "HERE", tmp_path)
    monkeypatch.setattr(f, "plan", lambda now: ("2026-12-18", "2026-12-28"))
    with pytest.raises(SystemExit, match="never rewritten"):
        f.main()
    assert (tmp_path / "v2" / "2026-12-18.csv").read_text() == "published"


def run_main(folder, monkeypatch, plans):
    (folder / "symbols.csv").write_text("symbol\nX\n")
    monkeypatch.setattr(f, "HERE", folder)
    monkeypatch.setattr(f, "plan", lambda now: plans.pop(0))
    monkeypatch.setattr(f, "download", lambda symbol, last: bars())
    return f.main()


def test_a_run_that_wakes_up_in_a_later_week_writes_nothing(tmp_path, monkeypatch):
    with pytest.raises(SystemExit, match="too late"):
        run_main(tmp_path, monkeypatch, [("2026-12-18", "2026-12-28"), ("2026-12-24", "2027-01-04")])
    assert not list(tmp_path.glob("**/2026*.csv"))


def test_a_linked_folder_cannot_lead_into_the_closed_record(tmp_path, monkeypatch):
    (tmp_path / "v2").symlink_to(tmp_path)
    with pytest.raises(SystemExit, match="link"):
        run_main(tmp_path, monkeypatch, [("2026-12-18", "2026-12-28")] * 2)
    assert not list(tmp_path.glob("2026*.csv"))


def test_the_file_is_precise_enough_for_the_scorer(tmp_path, monkeypatch):
    assert run_main(tmp_path, monkeypatch, [("2026-12-18", "2026-12-28")] * 2) == 0
    r = pd.read_csv(tmp_path / "v2" / "2026-12-18.csv").iloc[0]
    for edge, half in ((r.typical_high, r.typical_halfwidth_log), (r.wide_high, r.wide_halfwidth_log)):
        assert math.isclose(math.log(edge / r.close), half, abs_tol=1e-8)  # 0.00001 on a price of 1000
