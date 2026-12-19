# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "yfinance"]
# ///
"""Score a WeekBand forward record once the 5th session of its forecasts has closed, and append to its results.csv.

For every row of forward/FOLDER/YYYY-MM-DD.csv that is not in forward/FOLDER/results.csv yet, the closes from
forecast_from on are downloaded from Yahoo Finance (dividend- and split-adjusted, so the move includes a dividend paid
in between, as in the indicator's own audit). close_date is the 5th session after forecast_from in the exchange's calendar:
forecast_date, or a later day if the exchange closed unexpectedly in between. Such a day is added to CLOSED below by hand;
until then a week in which no symbol has a quote for one of the five sessions waits, because missing quotes alone do not
tell a closure from a hole in the price source. A row is scored once close_date closed at least 2 hours ago (New York
time). With move = ln(close on close_date / close on forecast_from):

    inside typical   |move| <= typical_halfwidth_log
    inside wide      typical_halfwidth_log < |move| <= wide_halfwidth_log
    outside          |move| >  wide_halfwidth_log
    no forecast      the indicator had no range for that symbol on forecast_from

A tie counts as inside. Rows are only ever appended, never changed or removed. A symbol whose prices cannot be
downloaded stays unscored and is tried again on the next run.

    uv run forward/score.py [--strict] v2

--strict writes nothing and exits 1 if any due row lacks prices (the weekly job uses it: never a partial week).
A row is judged by the half widths in its own file, so each record is scored against its own method. The folder is a
single plain name inside forward/ (no path, no link); links and anything but regular files in it are refused, and
nothing outside it is read or written. The first record, the files directly in forward/, was closed on 2026-12-19:
without a folder the script stops, so a job that still runs the old method cannot add to it.
"""
from __future__ import annotations

import math
import os
import re
import stat
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

from forecast import NYSECalendar

HERE = Path(__file__).resolve().parent
RESULTS = "results.csv"
NY = ZoneInfo("America/New_York")
HORIZON = 5
CLOSED: list[str] = []  # full days the exchange closed unexpectedly, such as "2025-01-09": add one as soon as it happens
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


def next_sessions(start: str) -> list[str]:
    """The HORIZON sessions after start: weekdays without the exchange's holidays and without CLOSED."""
    days = pd.bdate_range(pd.Timestamp(start) + timedelta(days=1), periods=HORIZON + 10)
    off = [*NYSECalendar().holidays(days[0], days[-1]), *pd.to_datetime(CLOSED)]
    return [d.date().isoformat() for d in days[~days.isin(off)][:HORIZON]]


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
    for start, week in forecasts.groupby("forecast_from", sort=False):
        sessions = next_sessions(start)
        day5 = sessions[-1]
        if not due(day5, now):
            continue
        rows = [r for r in week.itertuples(index=False) if (start, r.symbol) not in done]
        if not rows:
            continue
        closes = {}
        for r in week.itertuples(index=False):  # the scored ones too: they show on which days there were quotes
            if math.isfinite(float(r.typical_halfwidth_log)):
                c = get(r.symbol, start, (pd.Timestamp(r.forecast_date) + timedelta(days=10)).date().isoformat())
                closes[r.symbol] = c[(c > 0) & (c < math.inf)]  # an empty or impossible quote is a missing one
        # One symbol may lack a session in between, all of them together may not: see the docstring.
        gone = [d for d in sessions if closes and not any(d in c.index for c in closes.values())]
        if gone and missing is not None:
            missing.append(f"{gone[0]} for any symbol (if the exchange was closed, add the day to CLOSED in score.py)")
        for r in rows:
            if (start, r.symbol) in done:  # listed twice
                continue
            hw1, hw2 = float(r.typical_halfwidth_log), float(r.wide_halfwidth_log)
            c0 = c1 = move = float("nan")
            c = closes.get(r.symbol)
            if gone or day5 < r.forecast_date or (c is not None and not {start, day5} <= set(c.index)):
                print(f"warning: no closes for {r.symbol} from {start} to its 5th session yet: tried again next run",
                      file=sys.stderr)
                if missing is not None:
                    missing.append(f"{start} {r.symbol}")
                continue
            if c is not None:
                c0, c1 = float(c[start]), float(c[day5])
                move = math.log(c1 / c0)
            done.add((start, r.symbol))
            out.append({"forecast_from": start, "forecast_date": r.forecast_date, "close_date": day5, "symbol": r.symbol,
                        "close_from": c0, "close_on_date": c1, "move_log": move, "typical_halfwidth_log": hw1,
                        "wide_halfwidth_log": hw2, "result": classify(move, hw1, hw2),
                        "scored_at": now.astimezone(NY).isoformat(timespec="minutes")})
    return pd.DataFrame(out, columns=COLS)


WEEK_FILE = re.compile(r"\d{4}-\d{2}-\d{2}\.csv")


def _open(name: str, dir_fd: int, flags: int = os.O_RDONLY) -> int:
    """A regular file in the folder, opened without following a link; a link (even a dangling one) or anything other
    than a regular file raises OSError (O_NONBLOCK: a FIFO cannot make it wait). So does a file with a second name
    (hard link), which could be a file of the closed record."""
    fd = os.open(name, flags | os.O_NOFOLLOW | os.O_NONBLOCK, 0o644, dir_fd=dir_fd)
    s = os.fstat(fd)
    if not stat.S_ISREG(s.st_mode) or s.st_nlink != 1:
        os.close(fd)
        raise OSError(f"{name} is not a regular file of its own")
    return fd


def main_folder(name: str, strict: bool) -> int:
    """Score the record in forward/<name>/ into forward/<name>/results.csv; every file is opened relative to that
    folder without following links."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
        sys.exit(f"usage: score.py [--strict] FOLDER: FOLDER must be one plain folder name inside {HERE.name}/")
    top = os.open(HERE, os.O_RDONLY | os.O_DIRECTORY)
    try:
        folder = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=top)
    except OSError as exc:
        sys.exit(f"usage: score.py [--strict] FOLDER: {HERE.name}/{name} is not a folder (links are refused): {exc}")
    finally:
        os.close(top)
    try:
        return _score_folder(name, folder, strict)
    except OSError as exc:
        sys.exit(f"{HERE.name}/{name}: {exc}: stopped")
    finally:
        os.close(folder)


def _score_folder(name: str, folder: int, strict: bool) -> int:
    weeks = sorted(n for n in os.listdir(folder) if WEEK_FILE.fullmatch(n))
    if not weeks:
        print("nothing to score yet")
        return 0
    frames = []
    for n in weeks:
        with os.fdopen(_open(n, folder)) as f:
            frames.append(pd.read_csv(f, dtype={"symbol": str}))
    try:
        os.stat(RESULTS, dir_fd=folder, follow_symlinks=False)
        exists = True
    except FileNotFoundError:
        exists = False
    if exists:
        with os.fdopen(_open(RESULTS, folder)) as f:
            old = pd.read_csv(f, dtype=str)
    else:
        old = pd.DataFrame(columns=COLS)
    if list(old.columns) != COLS:
        sys.exit(f"{HERE.name}/{name}/{RESULTS} has unexpected columns: not touching it")
    missing: list[str] = []
    new = score(pd.concat(frames, ignore_index=True), set(zip(old["forecast_from"], old["symbol"])), datetime.now(NY),
                missing=missing)
    if strict and missing:
        print(f"error: no prices for {', '.join(missing)}: nothing written", file=sys.stderr)
        return 1
    if new.empty:
        print("nothing to score yet")
        return 0
    fd = _open(RESULTS, folder, os.O_WRONLY | os.O_APPEND | (0 if exists else os.O_CREAT | os.O_EXCL))
    with os.fdopen(fd, "a", newline="") as f:
        new.to_csv(f, header=not exists, index=False, float_format="%.6f")
    print(new[["forecast_from", "symbol", "move_log", "result"]].to_string(index=False))
    print(f"appended {len(new)} rows to {name}/{RESULTS}")
    return 0


def main() -> int:
    strict = "--strict" in sys.argv[1:]  # write nothing unless every due row can be scored
    folder = [a for a in sys.argv[1:] if a != "--strict"]
    if len(folder) > 1:
        sys.exit("usage: score.py [--strict] FOLDER: at most one FOLDER")
    if not folder:
        sys.exit("the first record in forward/ was closed on 2026-12-19, nothing is added to it. Current record: score.py v2")
    return main_folder(folder[0], strict)


if __name__ == "__main__":
    raise SystemExit(main())
