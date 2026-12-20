# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "yfinance"]
# ///
"""Write the week's WeekBand forecasts, forward/v2/YYYY-MM-DD.csv: one row per symbol of forward/symbols.csv.

YYYY-MM-DD is the last session of the week that has just ended. The half widths come from the method of
weekband_risk_tool.pine, computed here on Yahoo Finance daily bars (adjusted for dividends and splits):

1. Forecast: a regression on daily variances (squared overnight move + Garman-Klass) of the last day, 5 days and 22
   days, with the coefficients of Andersen, Bollerslev and Diebold (2007), Table 2B, log form, h = 5.
2. Scale: over the symbol's last 500 five-day windows that had ended by that close, the multiple of the forecast that
   lies at the 68.27 % point (typical range) and the 95.45 % point (wide range) of all 500. It is applied to the new
   forecast.

A symbol without 500 such windows gets a row without ranges. The file is written only between the week's last close and
the first open of the next week, never later, and an existing file is never overwritten. If one symbol has no bar for
the last session, nothing is written: run it again.

    uv run forward/forecast.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from pandas.tseries.holiday import (AbstractHolidayCalendar, GoodFriday, Holiday, USLaborDay, USMartinLutherKingJr,
                                    USMemorialDay, USPresidentsDay, USThanksgivingDay, nearest_workday,
                                    sunday_to_monday)

HERE = Path(__file__).resolve().parent
HORIZON, WINDOWS = 5, 500
LEVELS = [math.erf(1 / math.sqrt(2)), math.erf(math.sqrt(2))]  # 68.27 %, 95.45 %
B0, B_DAY, B_WEEK, B_MONTH = 0.001, 0.235, 0.363, 0.334
FLOOR = 0.01 / math.sqrt(252)  # lowest daily volatility
COLS = ["symbol", "forecast_from", "forecast_date", "close", "typical_low", "typical_high", "wide_low", "wide_high",
        "typical_halfwidth_log", "wide_halfwidth_log"]


class NYSECalendar(AbstractHolidayCalendar):
    """Full-day holidays. An unplanned closure is not in here; score.py then counts five actual sessions."""
    rules = [Holiday("New Year's Day", month=1, day=1, observance=sunday_to_monday),  # a Saturday is not observed
             USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay,
             Holiday("Juneteenth", month=6, day=19, start_date="2022-01-01", observance=nearest_workday),
             Holiday("Independence Day", month=7, day=4, observance=nearest_workday), USLaborDay, USThanksgivingDay,
             Holiday("Christmas Day", month=12, day=25, observance=nearest_workday)]


def plan(now: pd.Timestamp) -> tuple[str, str]:
    """(last session of the finished week, 5th session after it). Exits unless `now` lies between the two weeks."""
    now = now.tz_convert("America/New_York").tz_localize(None)
    days = pd.bdate_range(now.normalize() - pd.Timedelta(days=14), now.normalize() + pd.Timedelta(days=21))
    days = days[~days.isin(NYSECalendar().holidays(days[0], days[-1]))]
    ended = days + pd.Timedelta(hours=18) <= now  # two hours after the close, as in score.py
    last, ahead = days[ended][-1], days[~ended]
    if ahead[0].isocalendar()[:2] == last.isocalendar()[:2]:
        sys.exit("the week has not ended yet: nothing written")
    if now >= ahead[0] + pd.Timedelta(hours=9, minutes=30):
        sys.exit(f"too late: the week's first session opened on {ahead[0].date()} at 09:30 New York time. "
                 "A forecast is never filled in afterwards")
    return last.date().isoformat(), ahead[HORIZON - 1].date().isoformat()


def halfwidths(d: pd.DataFrame) -> tuple[float, float]:
    """Typical and wide half width in log price, from the close of the last row of d (open, high, low, close)."""
    o, h, lo, c = (d[k].where(d[k] > 0) for k in ("open", "high", "low", "close"))
    gk = (0.5 * np.log(h / lo) ** 2 - (2 * math.log(2) - 1) * np.log(c / o) ** 2).clip(lower=0)
    var = 1e4 * (np.log(o / c.shift(1)) ** 2 + gk).clip(lower=FLOOR**2)
    log_var = (B0 + B_DAY * np.log(var) + B_WEEK * np.log(var.rolling(5).mean())
               + B_MONTH * np.log(var.rolling(22).mean()))
    move = np.sqrt(np.exp(log_var) / 1e4).clip(lower=FLOOR) * math.sqrt(HORIZON)
    multiples = (np.log(c / c.shift(HORIZON)).abs() / move.shift(HORIZON)).dropna()
    if len(multiples) < WINDOWS:
        return float("nan"), float("nan")
    typical, wide = multiples.iloc[-WINDOWS:].quantile(LEVELS) * move.iloc[-1]
    return float(typical), float(wide)


def rows(last: str, forecast_date: str, prices: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """One row per symbol. Bars after `last` are cut off first: they cannot reach a forecast."""
    out = []
    for symbol, d in prices.items():
        d = d.loc[:last]
        if d.empty or d.index[-1] != pd.Timestamp(last):
            raise ValueError(f"no {last} bar for {symbol}")
        close, (t, w) = float(d["close"].iloc[-1]), halfwidths(d)
        out.append([symbol, last, forecast_date, close, *(close * math.exp(x) for x in (-t, t, -w, w)), t, w])
    return pd.DataFrame(out, columns=COLS)


def download(symbol: str, last: str) -> pd.DataFrame:
    import yfinance as yf

    end = pd.Timestamp(last) + pd.Timedelta(days=1)
    df = yf.download(symbol, start=end - pd.DateOffset(years=5), end=end, auto_adjust=True, progress=False,
                     multi_level_index=False)
    return df.rename(columns=str.lower)[["open", "high", "low", "close"]].dropna()


def main() -> int:
    last, forecast_date = plan(pd.Timestamp.now(tz="UTC"))
    target = HERE / "v2" / f"{last}.csv"
    if target.exists():
        sys.exit(f"{target.name} exists: a forecast is never rewritten")
    symbols = pd.read_csv(HERE / "symbols.csv", comment="#")["symbol"]
    try:
        df = rows(last, forecast_date, {s: download(s, last) for s in symbols})
    except (ValueError, KeyError) as exc:
        sys.exit(f"{exc}: nothing written, try again later. No longer traded or a new ticker? See the steps above "
                 "DELISTED in score.py")
    if plan(pd.Timestamp.now(tz="UTC")) != (last, forecast_date):  # the download took time: still before the same open?
        sys.exit("too late: this week has started while the script was running. Nothing written")
    if target.parent.is_symlink():
        sys.exit("v2 is a link: refused, nothing written")
    target.parent.mkdir(exist_ok=True)
    df.to_csv(target, index=False, float_format="%.9f", mode="x")
    print(df.to_string(index=False))
    print(f"wrote v2/{target.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
