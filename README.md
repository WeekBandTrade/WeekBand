# WeekBand

Two free TradingView indicators (Pine Script v6) that show how far a price has usually moved over the next 5 trading
days, and how often past closes stayed inside the ranges given for them. They are risk tools: they do not say when to
buy or sell, and they do not predict direction.

| File | What it is |
|---|---|
| `weekband_risk_tool.pine` | WeekBand Risk Tool: the 5-day ranges, the band audit table and a position size for your stop |
| `weekband_lite.pine` | WeekBand Lite: the same model and bands, with fewer elements on the chart |
| `descriptions/` | The published descriptions: English as on TradingView, and German |
| `VALIDATION.md` | How each tested figure in the descriptions was measured: method, data period, sample size, result |

## Use

Add the script from TradingView's public library, or paste a file into the Pine Editor and add it to a daily (1D)
chart. Settings and limits are in the descriptions, the tests behind their figures in `VALIDATION.md`.

## Licence

Mozilla Public License 2.0, see `LICENSE`.

For information and education only. Not investment advice.
