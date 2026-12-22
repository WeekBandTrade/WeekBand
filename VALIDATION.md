# Validation: what was tested and what was not

**This file gives no measured percentages, on purpose.** How the ranges really do is recorded week by week in the
[forward record](forward/README.md), where every forecast is published before its week begins. A test on past prices
cannot replace that. The earlier version of this file described the previous model and its backtest figures; it is in the
repository's history, and we no longer use those figures.

## The method

- **Forecast.** Each day's variance is the squared overnight move plus the Garman-Klass estimate from open, high, low and
  close. A regression on the last day, the last 5 and the last 22 days gives the forecast for the next 5 trading days. Its
  coefficients are the published ones of Andersen, Bollerslev and Diebold (2007), Review of Economics and Statistics 89(4),
  Table 2B, log form, estimated there on S&P 500 futures. The published regression also has a term for price jumps. Daily
  bars do not show jumps separately, so the script leaves that term out.
- **Scale.** For each of the last 500 five-day windows of the chart that have ended, the script divides the move by the
  forecast made for that window. The 68.27 % and 95.45 % points of these 500 ratios are the two multiples applied to
  today's forecast. They follow the chart's own history and are recalculated on every bar.
- **Targets.** The typical range is built to hold about 68 % of the closes 5 trading days later, the wide range about 95 %.
  These are the targets of the calculation, not its results.

## What was tested

- **Question:** does the close 5 trading days later fall inside the ranges about as often as they aim at? Each range used
  only data from before its window.
- **First test, ten symbols together,** on 19 December 2026: daily bars of SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, META
  and TSLA. The rules for a pass were written down before the test period was opened. The method passed them on these ten
  symbols as a group. They are on the list because of this group result, not because of a result for each symbol.
- **Second test, other large US stocks one by one,** on 20 December 2026. Each of them is on the list only if, in both test
  periods (January 2011 to July 2022 and July 2022 to December 2026, some stocks start later), the close landed inside both
  ranges about as often as targeted, within a tolerance fixed before the test. Some stocks did not meet it and are not on the
  list. On the list since then:

  GOOGL, AVGO, LLY, BRK.B, WMT, JPM, MU, V, AMD, XOM, JNJ, MA, ABBV, COST, UNH, PG, HD, CVX, MRK, KO, PEP, BAC, PFE, TMO,
  CSCO, MCD, ABT, ACN, DHR, ADBE, CRM, NFLX, INTC, QCOM, TXN, ORCL, IBM, NKE, DIS, VZ, CMCSA, WFC, C, GS, MS, AXP, BLK,
  SCHW, USB, CAT, DE, BA, HON, GE, MMM, UPS, FDX, LMT, RTX, UNP, LOW, SBUX, BKNG, MDT, AMGN, GILD, BMY, CVS, CI, ISRG,
  SYK, PM, MO, MDLZ, COP, SLB, EOG, NEE, DUK, SO, LIN, AMT, SPG, PLD, AMAT, INTU, NOW, GM, F.
- **Not passed as a group:** 14 of these stocks are in the [forward record](forward/README.md): GOOGL, AVGO, LLY, BRK.B, WMT,
  JPM, MU, V, AMD, XOM, JNJ, MA, ABBV and COST. Judged together, they did not pass every check that the first ten passed. In
  the first period their typical range was too narrow in calm markets and too wide in volatile ones. In the second, too many
  of the closes outside the wide range were above it and not below.
- **Every other symbol** shows its numbers with a note that it is not on the list of tested symbols. The list applies to the
  US listings only. Crypto was not tested and has a note of its own. Apart from that, the note is the same for a symbol that
  was never tested and for one that was tested and is not on the list: the stocks that did not meet the rule or had too short
  a history for it, and the Select Sector SPDR funds. The funds were an extra check and, by the rules set beforehand, are
  kept apart from the list. As a group they did not pass every check either.
- **The script against the reference:** the Pine script was run offline on the full history of the first ten symbols and of
  ABBV, AVGO and JPM. It gives the same ranges as the reference calculation in Python.
  [forward/forecast.py](forward/forecast.py) uses the same method.
- **On TradingView:** eleven ranges on single past days were compared on the chart on 19 December 2026. Nine matched
  almost exactly and DIA on 18 December 2026 differed slightly. IWM on 17 December 2026 was outside the tolerance set
  beforehand. The two price sources report different opening prices for 17 December, and these ranges differ with them.

## What this does not show

- **Not that it beats simpler methods.** In the first test, the only one of the two that compared methods, other standard volatility
  methods, scaled the same way, did about as well. The scaling on the chart's own history is what brings the ranges close to
  their targets on average.
- **Not equal accuracy at all times.** The typical range tends to be too narrow in calm markets and too wide in volatile ones.
- **Not accepted in an earlier study.** With rules also set beforehand, this method met four of five criteria there and was
  not accepted: closes inside and outside the typical range did not follow each other at random.
- **Not a blind test.** The test years had been looked at in earlier studies. The formula was chosen in one of them, on
  prices of every symbol on the list except DIA.
- **Not much about a single symbol.** For a stock tested one by one, being on the list means that the scaling on the chart's
  own history worked there on average. The tolerance is wide, so smaller errors go unnoticed. Being on the list does not mean
  that the forecast is good. The first ten are on the list for their group result only; by the rule of the second test, not
  all of them would be.
- **Not a probability for one trade.** The targets are averages over many weeks. On one symbol, 250 windows scatter widely
  around them.
- **Nothing about the way there.** Only the close on the fifth day was tested. On the way the price reaches an edge more often
  than it closes outside it, so a stop on the edge is not safe from ordinary movement.
- **Nothing about direction,** entries, exits or profit.
- **Survivors only.** The tested companies are large today. Companies that shrank or were delisted are missing.
- **Other prices.** Both tests used Yahoo Finance daily bars. TradingView's data can differ, and the ranges with them.
- **Earnings are not treated separately.** A move on a report can be much larger than the range.

## WeekBand Lite and the previous scripts

WeekBand Lite computes its ranges with the same code as the main script, so the tests above hold for both. Until
December 2026 it used the previous method. That method is kept in `legacy/`: a linear model with two fixed factors, the
same for every symbol. In the test on the first ten symbols, its typical range held fewer closes than its target. That is
why the scripts changed. The previous method's [forward record](forward/README.md) is closed.

## A test that failed: the stop-probability table

We built a table that gave the chance that a stop is hit within 1, 5 or 20 days, and tested it against criteria fixed
beforehand. It failed, so it is not in the scripts, and the scripts show no probability of a stop being hit.
