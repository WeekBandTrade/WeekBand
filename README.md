# WeekBand

- **What it shows:** where the close 5 trading days ahead has usually landed (a typical and a wide range), how often past closes stayed inside the ranges given for them, and a position size for a stop at the range edge.
- **What it doesn't:** no buy or sell signals, and no direction.
- **Who it's for:** traders who hold stocks for days to weeks and want a stop and a position size that fit how far the stock usually moves.

| File | What it is |
|---|---|
| `weekband_risk_tool.pine` | The current script (called WeekBand on the chart and WeekBand Chart-Calibrated in your own list of scripts on TradingView): the 5-day ranges, the band audit table and a position size for your stop |
| `weekband_lite.pine` | WeekBand Lite: the same ranges with fewer elements on the chart, and no position size. It is in this repo only, not on TradingView |
| `legacy/` | The previous scripts, retired in December 2026 |
| `descriptions/` | The descriptions: English in TradingView's markup, and German |
| `VALIDATION.md` | What was tested, on which symbols, and what that does not show |
| `forward/` | The weekly forecasts and their scores, see Track record |

## How the ranges are made

A volatility formula with published coefficients (Andersen, Bollerslev and Diebold, 2007) forecasts the size of the next
5 trading days' move from the chart's own daily bars. The script then looks at the last 500 finished five-day windows of
the same chart and asks how many times that forecast a range had to be wide to hold the target share of closes. That
multiple is applied to today's forecast. The same is done on every chart, and the multiples never come from other symbols.

The ranges are built to hold about 68 % (typical) and about 95 % (wide) of the closes 5 trading days later. These are
targets, not results. Results are in the forward record only.

Tested on past daily prices: SPY, QQQ, IWM, DIA and the large US stocks listed in [VALIDATION.md](VALIDATION.md). The first
ten symbols were tested together, the other stocks later, one by one. Judged as a group, the 14 of them that are in the
forward record did not pass every check that the first ten passed; VALIDATION.md says which. Every other symbol shows its
numbers with a note that it is not on the list; crypto has a note of its own. Known weak spot: the typical range tends to be
too narrow in calm markets and too wide in volatile ones.

## Install

1. Open `weekband_risk_tool.pine` here and press "Copy raw file". On TradingView, open the Pine Editor, open the menu beside
   the script's name and choose Create new → Indicator. Select all and paste the code over the template.
2. Save, then Add to chart on a daily (1D) chart. A range appears once the symbol has 527 daily bars.

TradingView Basic allows only one saved script. If you already have one, don't paste over it: saving WeekBand would
replace it. WeekBand Lite (`weekband_lite.pine`) installs the same way; on Basic, pick one of the two.

Settings and limits are in the descriptions.

## Track record

Every week the forecasts for a fixed list of 23 symbols are committed before the week's first session and scored
after it: [forward/README.md](forward/README.md). A published forecast is never edited, and misses stay in the file.
The method changed on 19 December 2026. The previous method's record is closed and stays as it was; the current
method has its own record, and the two are never merged.

## Licence

Mozilla Public License 2.0, see `LICENSE`.

For information and education only. Not investment advice.
