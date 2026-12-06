# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "yfinance"]
# ///
"""Score the WeekBand forward forecasts once their 5th session has closed, and append them to forward/results.csv.

For every row of forward/YYYY-MM-DD.csv that is not in results.csv yet, the closes from forecast_from on are
downloaded from Yahoo Finance (dividend- and split-adjusted, so the move includes a dividend paid in between, as in
the indicator's own audit). close_date is the 5th session after forecast_from in that download: forecast_date, or a
later day if the exchange closed unexpectedly in between. A row is scored once close_date closed at least 2 hours ago
(New York time). With move = ln(close on close_date / close on forecast_from):

    inside typical   |move| <= typical_halfwidth_log
    inside wide      typical_halfwidth_log < |move| <= wide_halfwidth_log
    outside          |move| >  wide_halfwidth_log
    no forecast      the indicator had no range for that symbol on forecast_from

A tie counts as inside. Rows are only ever appended, never changed or removed. A symbol whose prices cannot be
downloaded stays unscored and is tried again on the next run.

    uv run forward/score.py [--strict]

--strict writes nothing and exits 1 if any due row lacks prices (the weekly job uses it: never a partial week).
"""
from __future__ import annotations

import math
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results.csv"
NY = ZoneInfo("America/New_York")
HORIZON = 5
COLS = ["forecast_from", "forecast_date", "close_date", "symbol", "close_from", "close_on_date", "move_log", "typical_halfwidth_log",
        "wide_halfwidth_log", "result", "scored_at"]


def classify(move: float, hw1: float, hw2: float) -> str:
    if not (math.isfinite(hw1) and math.isfinite(hw2)):
        return "no forecast"
    return "inside typical" if abs(move) <= hw1 else "inside wide" if abs(move) <= hw2 else "outside"


def due(forecast_date: str, now: datetime) -> bool:
    """True once the forecast_date session (16:00 New York) closed two hours ago."""
    close = datetime.fromisoformat(forecast_date).replace(hour=18, tzinfo=NY)
    return now >= close


def download(symbol: str, start: str, end: str) -> pd.Series:
    """Adjusted daily closes from start to end (both included), index = date string, oldest first."""
    import yfinance as yf

    df = yf.download(symbol, start=start, end=(pd.Timestamp(end) + timedelta(days=1)).date().isoformat(),
                     auto_adjust=True, progress=False)
    if df is None or df.empty:
        return pd.Series(dtype=float)
    close = df["Close"]
    close = close.iloc[:, 0] if isinstance(close, pd.DataFrame) else close
    return pd.Series(close.to_numpy(float), index=[d.date().isoformat() for d in close.index])


def score(forecasts: pd.DataFrame, done: set[tuple[str, str]], now: datetime, get=download,
          missing: list[str] | None = None) -> pd.DataFrame:
    """New result rows for the due, unscored forecasts; `get(symbol, start, end)` returns closes by date.
    Symbols left unscored for lack of prices are added to `missing`."""
    out = []
    for r in forecasts.itertuples(index=False):
        if (r.forecast_from, r.symbol) in done or not due(r.forecast_date, now):  # close_date is never before forecast_date
            continue
        hw1, hw2 = float(r.typical_halfwidth_log), float(r.wide_halfwidth_log)
        c0 = c1 = move = float("nan")
        day5 = r.forecast_date
        if math.isfinite(hw1):
            end = (pd.Timestamp(r.forecast_date) + timedelta(days=10)).date().isoformat()
            closes = get(r.symbol, r.forecast_from, end)
            after = [d for d in closes.index if d > r.forecast_from]
            if r.forecast_from not in closes.index or len(after) < HORIZON:
                print(f"warning: no closes for {r.symbol} from {r.forecast_from} to its 5th session yet: tried again next run",
                      file=sys.stderr)
                if missing is not None:
                    missing.append(f"{r.forecast_from} {r.symbol}")
                continue
            day5 = after[HORIZON - 1]
            if not due(day5, now):
                continue
            c0, c1 = float(closes[r.forecast_from]), float(closes[day5])
            move = math.log(c1 / c0)
        done.add((r.forecast_from, r.symbol))
        out.append({"forecast_from": r.forecast_from, "forecast_date": r.forecast_date, "close_date": day5, "symbol": r.symbol,
                    "close_from": c0, "close_on_date": c1, "move_log": move, "typical_halfwidth_log": hw1,
                    "wide_halfwidth_log": hw2, "result": classify(move, hw1, hw2),
                    "scored_at": now.astimezone(NY).isoformat(timespec="minutes")})
    return pd.DataFrame(out, columns=COLS)


def main() -> int:
    strict = "--strict" in sys.argv[1:]  # write nothing unless every due row can be scored
    weeks = sorted(p for p in HERE.glob("*.csv") if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.csv", p.name))
    forecasts = pd.concat([pd.read_csv(p, dtype={"symbol": str}) for p in weeks], ignore_index=True)
    old = pd.read_csv(RESULTS, dtype=str) if RESULTS.exists() else pd.DataFrame(columns=COLS)
    if list(old.columns) != COLS:
        sys.exit(f"{RESULTS} has unexpected columns: not touching it")
    missing: list[str] = []
    new = score(forecasts, set(zip(old["forecast_from"], old["symbol"])), datetime.now(NY), missing=missing)
    if strict and missing:
        print(f"error: no prices for {', '.join(missing)}: nothing written", file=sys.stderr)
        return 1
    if new.empty:
        print("nothing to score yet")
        return 0
    new.to_csv(RESULTS, mode="a", header=not RESULTS.exists(), index=False, float_format="%.6f")
    print(new[["forecast_from", "symbol", "move_log", "result"]].to_string(index=False))
    print(f"appended {len(new)} rows to {RESULTS.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
