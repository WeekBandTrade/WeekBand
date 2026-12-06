# Validation: how the tested figures were measured

Both descriptions have a section "What was tested". This file explains every figure in it: the method in plain
words, the data period, the sample size and the result. The Lite description repeats part of the Risk Tool's
figures, with the same values. The figures are rounded exactly as in the descriptions.

## Common to all tests

- **Data.** Yahoo daily bars, adjusted for splits and dividends, up to 25 November 2026. TradingView's data differ,
  so the values on a chart can differ from the tested ones.
- **A window.** Each trading day of a symbol with a forecast starts one five-day window: the forecast is made
  at that day's close, and the window ends at the close five trading days later.
- **Inside a range.** A window counts as inside the typical range when the absolute five-day move, in log price, was
  no larger than the half width of the typical range made on the first day. The same with the wide range.
- **No look at the tested year.** Each year from 2015 to 2026 was forecast by a model fitted only on earlier years.
  The band widths for that year (the factor k in the descriptions) were measured only on forecasts for earlier
  years, each made by a model that had not been fitted on that year, and only on windows that had ended before
  the tested year began: k is the factor that put 68 % (typical range) or 95 % (wide range) of those earlier
  windows inside.
- **Counts are not independent.** Windows overlap day by day, and stocks move together, so the effective sample is
  smaller than the counts below.
- **Survivorship.** The stocks were large when they were picked. Companies that shrank or were delisted are
  missing, which flatters the figures somewhat.

## 1. The 100 stocks the model was fitted on

Description: 100 large US stocks, 2015 to 2026, 298,337 five-day windows; inside the typical range in 67.5 % of
windows and inside the wide range in 94.8 %; by year between 64.7 % (2018) and 72.8 % (2015).

- **Method.** As above: every window of every stock, each year forecast and sized without data from that year.
  The shares are pooled over all stocks and years. For the yearly figures, the same count per year.
- **Period.** Forecasts from 2015 to 18 November 2026.
- **Sample.** 298,337 windows of 100 stocks; 25,100 windows in 2018 and 24,869 in 2015.
- **Result.** Typical range 67.5 %, wide range 94.8 %. Typical range by year: lowest 64.7 % (2018), highest
  72.8 % (2015).

## 2. Symbols the model was never fitted on

Description: 49 other US stocks 68.4 % and 95.2 %; SPY, QQQ and IWM 67.7 % and 96.4 %; ten large crypto coins
70.1 % and 93.4 %.

- **Method.** The yearly models and band widths of section 1, fitted and measured on the 100 stocks only, were
  applied unchanged to symbols that are not among them. The symbol lists were fixed before the first run and not
  changed afterwards. Fifty further US stocks were picked; the data download failed for one of them, so 49 were
  tested. Crypto trades every day, so its five days are five of its own daily bars; its SPY and VIX inputs are
  the last US values. A market counts as supported by a rule written before any result: at least 1,000 windows,
  typical range between 64 % and 72 %, wide range between 93 % and 97 %. All three groups passed. Crypto passed, but the scripts show it as not validated: it trades every day,
  so five daily bars are not a trading week. The scripts count as validated only daily charts of US-listed stocks
  and of SPY, QQQ and IWM. Forex was not
  tested: its data has no volume, so one of the model's inputs cannot be computed.
- **Period.** 2015 to 2026, as in section 1. A coin enters when its data starts, so the early years hold fewer
  coins.
- **Sample.** 49 stocks: 146,412 windows. SPY, QQQ and IWM: 8,964 windows. Ten coins (BTC, ETH, BNB, SOL, XRP,
  ADA, DOGE, TRX, LINK, LTC, each against the US dollar): 31,825 windows.
- **Result.** 49 stocks: 68.4 % and 95.2 %. SPY, QQQ and IWM: 67.7 % and 96.4 %. Ten coins: 70.1 % and 93.4 %.
  The first figure is the typical range, the second the wide range.

## 3. How often an edge of the typical range was reached

Description (Risk Tool): in 30.3 % of windows a daily low reached the lower edge within the 5 days, and in 33.1 %
a daily high reached the upper edge (100 stocks, 2015 to 2025, 276,137 windows). Lite gives the lower edge only.

- **Method.** The windows and bands of section 1. A window counts for the lower edge when at least one of its five
  daily lows reached the lower edge of the typical range made on the first day, and for the upper edge when at
  least one of its five daily highs reached the upper edge. These are measured frequencies of the past, not
  probabilities for a trade.
- **Period.** 2015 to 2025. The figure was fixed when the model in the scripts was exported; 2026 is not in it.
- **Sample.** 276,137 windows of 100 stocks.
- **Result.** Lower edge 30.3 %, upper edge 33.1 %.

## 4. How much a single stock scatters

Description: over 250 consecutive windows of a single stock, nine in ten readings lay between 58.4 % and 76.4 %
for the typical range, between 90.4 % and 98.4 % for the wide range, and between 21.6 % and 40.0 % for the lower
edge being reached. Lite gives the first two.

- **Method.** On the windows of section 1, every run of 250 consecutive windows of one stock is one reading, the
  way the audit table in the scripts shows it on one day. For each reading the three shares were computed (inside
  the typical range, inside the wide range, lower edge reached). The ranges run from the 5th to the 95th
  percentile of all readings, so nine in ten readings lay inside them. Readings of one stock overlap day by day:
  the ranges describe how readings were spread, they are not a test.
- **Period.** 2015 to 2026. The last windows of the readings fall between 29 December 2015 and 18 November 2026.
- **Sample.** 273,437 readings of 100 stocks, from the 298,337 windows of section 1.
- **Result.** Typical range 58.4 % to 76.4 %, wide range 90.4 % to 98.4 %, lower edge reached 21.6 % to 40.0 %.

## 5. Comparison with plain 20-day volatility

Description: bands built from the plain 20-day volatility and calibrated the same way covered 67.9 % and 95.1 %
in the same test.

- **Method.** In place of the model's forecast, the volatility of the last 20 daily returns up to the forecast
  day (root mean square of the daily log returns, annualised) was used as the forecast. Its band widths were
  measured the same way, on earlier years only. The windows are those of section 1.
- **Period.** 2015 to 2026.
- **Sample.** 298,337 windows of 100 stocks.
- **Result.** Typical range 67.9 %, wide range 95.1 %, against 67.5 % and 94.8 % for the model's bands. Both are
  sized about right on average. The test does not show that the model beats the simpler bands.
