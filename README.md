# WeekBand

![WeekBand Risk Tool on a daily Apple (AAPL) chart](images/risk_tool_aapl_1d.png)

- **What it shows:** where the close 5 trading days ahead has usually landed (a typical and a wide range), how often past closes stayed inside the ranges given for them, and a position size for a stop at the range edge.
- **What it doesn't:** no buy or sell signals, and no direction.
- **Who it's for:** traders who hold stocks for days to weeks and want a stop and a position size that fit how far the stock usually moves.

| File | What it is |
|---|---|
| [`weekband_risk_tool.pine`](weekband_risk_tool.pine) | WeekBand Risk Tool: the 5-day ranges, the band audit table and a position size for your stop |
| [`weekband_lite.pine`](weekband_lite.pine) | WeekBand Lite: the same model and bands, with fewer elements on the chart. It is in this repo only, not on TradingView |
| [`descriptions/`](descriptions/) | The descriptions: English in TradingView's markup, and German |
| [`VALIDATION.md`](VALIDATION.md) | How each tested figure in the descriptions was measured: method, data period, sample size, result |
| [`forward/`](forward/README.md) | The weekly forecasts and their scores, see Track record |

## Install

1. In the Pine Editor, create a new indicator (Open → New indicator), select all and paste the whole of
   `weekband_risk_tool.pine` over the template.
2. Save, then Add to chart on a daily (1D) chart.

TradingView Basic allows only one saved script. If you already have one, don't paste over it: saving WeekBand would
replace it. WeekBand Lite (`weekband_lite.pine`) installs the same way; on Basic, pick one of the two.

Settings and limits are in the descriptions, the tests behind their figures in `VALIDATION.md`.

## Track record

Every week the forecasts for a fixed list of 23 symbols are committed before the week's first session and scored
after it: [forward/README.md](forward/README.md). A published forecast is never edited, and misses stay in the file.

## Licence

Mozilla Public License 2.0, see `LICENSE`.

For information and education only. Not investment advice.
