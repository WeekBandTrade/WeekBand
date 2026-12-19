# Validation: what was tested and what was not

**This file gives no measured percentages, on purpose.** How the ranges really do is recorded week by week in the
[forward record](forward/README.md), where every forecast is published before its week begins. A test on past prices
cannot replace that. The earlier version of this file described the previous model and its backtest figures; it is in the
repository's history, and we no longer use those figures.

## The method

- **Forecast.** Each day's variance is the squared overnight move plus the Garman-Klass estimate from open, high, low and
  close. A regression on the last day, the last 5 and the last 22 days gives the forecast for the next 5 trading days. Its
  coefficients are the published ones of Andersen, Bollerslev and Diebold (2007), Review of Economics and Statistics 89(4),
  Table 2B, log form, estimated there on S&P 500 futures.
- **Scale.** For each of the last 500 five-day windows of the chart that have ended, the script divides the move by the
  forecast made for that window. The 68.27 % and 95.45 % points of these 500 ratios are the two multiples applied to
  today's forecast. They follow the chart's own history and are recalculated on every bar.
- **Targets.** The typical range is built to hold about 68 % of the closes 5 trading days later, the wide range about 95 %.
  These are the targets of the calculation, not its results.

## What was tested

- **Symbols:** daily bars of SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, META and TSLA. Nothing else. On any other symbol the
  script shows its numbers with a "not tested" note.
- **Question:** does the close 5 trading days later fall inside the ranges about as often as they aim at? The rules for a pass
  were written down before the test period was opened, and each range used only data from before its window.
- **Answer:** the method passed those rules on these ten symbols.
- **The script against the reference:** the Pine script was run offline on the full history of the ten symbols and gives the
  same ranges as the reference calculation in Python. [forward/forecast.py](forward/forecast.py) uses the same method.
- **On TradingView:** eleven ranges on single past days were compared on the chart on 19 December 2026. Ten were within
  the tolerance set beforehand. For the eleventh, IWM on 17 December 2026, the two price sources report a different opening
  price, and the range differs with it.

## What this does not show

- **Not that it beats simpler methods.** Other standard volatility methods, scaled the same way, did about as well. The scaling
  on the chart's own history is what brings the ranges close to their targets on average.
- **Not equal accuracy at all times.** The typical range tends to be too narrow in calm markets and too wide in volatile ones.
- **Not a blind test.** The test years had been looked at in earlier studies of other methods.
- **Not a probability for one trade.** The targets are averages over many weeks. On one symbol, 250 windows scatter widely
  around them.
- **Nothing about the way there.** Only the close on the fifth day was tested. On the way the price reaches an edge more often
  than it closes outside it, so a stop on the edge is not safe from ordinary movement.
- **Nothing about direction,** entries, exits or profit.
- **Survivors only.** The ten symbols are large today. Companies that shrank or were delisted are missing.
- **Other prices.** The test used Yahoo Finance daily bars. TradingView's data can differ, and the ranges with them.
- **Earnings are not treated separately.** A move on a report can be much larger than the range.

## WeekBand Lite and the previous script

WeekBand Lite and `legacy/weekband_risk_tool_v1.pine` use the previous method: a linear model with two fixed factors, the same
for every symbol. In the test on the ten symbols above, its typical range held fewer closes than its target. That is why
the main script changed. The previous method's [forward record](forward/README.md) is closed.

## A test that failed: the stop-probability table

We built a table that gave the chance that a stop is hit within 1, 5 or 20 days, and tested it against criteria fixed
beforehand. It failed, so it is not in the scripts, and the scripts show no probability of a stop being hit.
