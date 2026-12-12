# WeekBand forward tracker

[Deutsch weiter unten](#deutsch)

## English

**What is tracked.** Every week, at the close of the last trading day (Friday, or Thursday before a Friday holiday), WeekBand's 5-day forecast for a fixed list of 23 symbols:
SPY, QQQ, IWM and the 20 largest US companies by market cap on 4 December 2026 that WeekBand could forecast ([symbols.csv](symbols.csv); SpaceX and Anthropic were listed too recently).
The list does not change. If it ever has to, the change gets a dated note in that file.

**The forecasts.** `YYYY-MM-DD.csv` holds one row per symbol, made from that Friday's close:
- `forecast_date`: the 5th trading day after the Friday.
- `typical_low` to `typical_high`: the typical range, as the indicators draw it.
- `wide_low` to `wide_high`: the wide range.

The numbers come from the same calculation as the WeekBand indicators on a daily chart, on Yahoo Finance prices. The
chart uses TradingView's prices, so a range can differ from the chart by a few cents (on 4 December 2026 by less than
0.01 % of the price). The file is committed before the next week's first session; the commit time shows that. A forecast file is never edited after it is published.

**How it is scored.** [score.py](score.py) runs after the 5th session (`uv run forward/score.py`) and appends one row
per forecast to [results.csv](results.csv). The move is the change from the Friday close to the close on the
5th trading day after it (`close_date`: `forecast_date`, or later if the exchange closed unexpectedly), on dividend-adjusted prices (as in the indicators' own check), so a dividend paid in between counts
as part of the move.

| Result | Meaning |
|--------|---------|
| inside typical | The close on `close_date` is inside the typical range |
| inside wide | Outside the typical range, inside the wide range |
| outside | Outside the wide range |

A close exactly on a boundary counts as inside. Over many weeks, about 68 % of the closes should land inside the
typical range and about 95 % inside the wide range. Rows are only appended: misses stay in the file forever.

**When the record is reviewed.** Set on 2026-12-12, before the second week was scored, and not changed afterwards.
A single week is never judged: the 23 prices often move together, and in a backtest of the same 23 symbols
(2015-01-02 to 2026-11-13, 620 weeks, each year forecast by a model fitted only on earlier years, as in
[VALIDATION.md](../VALIDATION.md)) 21 % of the weeks had 11 or fewer closes inside the typical range. After 26 and
after 52 scored weeks, counting from the week of 4 December 2026, all weeks so far are pooled. If the share inside
either range is outside these limits, the model gets a review:

| After | Inside typical | Inside wide |
|-------|----------------|-------------|
| 26 weeks | 59.7 % to 73.4 % | 90.5 % to 97.7 % |
| 52 weeks | 61.7 % to 70.7 % | 92.4 % to 96.8 % |

The limits are the 2.5 % and 97.5 % points of all 26-week and 52-week stretches in that backtest; there, 7.7 % and
9.8 % of the stretches crossed a limit by chance. A review gets a dated note here. It never edits a published
forecast, results.csv or symbols.csv, and a changed model would get its own record.

**Not advice.** These are historical records of what the forecast said and what happened. They do not tell you
whether to buy or sell anything, and past results do not promise future ones.

## Deutsch

**Was verfolgt wird.** Jede Woche, zum Schlusskurs am letzten Handelstag (Freitag, oder Donnerstag vor einem Feiertag am Freitag), die 5-Tage-Prognose von WeekBand für eine feste Liste
von 23 Symbolen: SPY, QQQ, IWM und die 20 grössten US-Unternehmen nach Börsenwert am 4. Dezember 2026, für die WeekBand eine Prognose hat
([symbols.csv](symbols.csv); SpaceX und Anthropic sind zu kurz an der Börse). Die Liste ändert sich nicht. Muss sie je geändert werden, steht in der Datei eine
datierte Notiz dazu.

**Die Prognosen.** `JJJJ-MM-TT.csv` enthält eine Zeile pro Symbol, ausgehend vom Schlusskurs an diesem Freitag:
- `forecast_date`: der 5. Handelstag nach dem Freitag.
- `typical_low` bis `typical_high`: der übliche Bereich, wie ihn die Indikatoren zeichnen.
- `wide_low` bis `wide_high`: der weite Bereich.

Die Zahlen stammen aus derselben Berechnung wie die WeekBand-Indikatoren auf einem Tageschart, mit Kursen von Yahoo
Finance. Der Chart rechnet mit den Kursen von TradingView, ein Bereich kann daher um ein paar Cent vom Chart abweichen
(am 4. Dezember 2026 um weniger als 0,01 % des Kurses). Die Datei wird vor dem ersten Handelstag der neuen Woche
eingecheckt; die Commit-Zeit belegt das. Eine veröffentlichte Prognosedatei wird
nie mehr geändert.

**Wie bewertet wird.** [score.py](score.py) läuft nach dem 5. Handelstag (`uv run forward/score.py`) und hängt pro
Prognose eine Zeile an [results.csv](results.csv) an. Die Bewegung ist die Veränderung vom Schlusskurs am Freitag zum
Schlusskurs am 5. Handelstag danach (`close_date`: `forecast_date`, oder später, falls die Börse unerwartet
geschlossen war), auf dividendenbereinigten Kursen (wie in der eigenen Prüfung der Indikatoren); eine
Dividende dazwischen zählt also zur Bewegung.

| Ergebnis | Bedeutung |
|----------|-----------|
| inside typical | Der Schlusskurs am `close_date` liegt im üblichen Bereich |
| inside wide | Ausserhalb des üblichen, aber im weiten Bereich |
| outside | Ausserhalb des weiten Bereichs |

Ein Schlusskurs genau auf einer Grenze zählt als innerhalb. Über viele Wochen sollten etwa 68 % der Schlusskurse im
üblichen Bereich liegen und etwa 95 % im weiten. Zeilen werden nur angehängt: Fehltreffer bleiben für immer stehen.

**Wann die Bilanz geprüft wird.** Festgelegt am 12.12.2026, bevor die zweite Woche bewertet war, und danach nicht
mehr geändert. Eine einzelne Woche wird nie beurteilt: Die 23 Kurse bewegen sich oft gemeinsam, und in einem
Backtest derselben 23 Symbole (2.1.2015 bis 13.11.2026, 620 Wochen, jedes Jahr von einem Modell prognostiziert, das
nur auf früheren Jahren angepasst wurde, wie in [VALIDATION.md](../VALIDATION.md)) lagen in 21 % der Wochen 11 oder
weniger Schlusskurse im üblichen Bereich. Nach 26 und nach 52 bewerteten Wochen, gezählt ab der Woche vom
4. Dezember 2026, werden alle bisherigen Wochen zusammengezählt. Liegt der Anteil in einem der beiden Bereiche
ausserhalb dieser Grenzen, wird das Modell geprüft:

| Nach | Im üblichen Bereich | Im weiten Bereich |
|------|---------------------|-------------------|
| 26 Wochen | 59,7 % bis 73,4 % | 90,5 % bis 97,7 % |
| 52 Wochen | 61,7 % bis 70,7 % | 92,4 % bis 96,8 % |

Die Grenzen sind die 2,5-%- und 97,5-%-Punkte aller 26- und 52-Wochen-Abschnitte in diesem Backtest; dort lagen
7,7 % und 9,8 % der Abschnitte zufällig ausserhalb. Eine Prüfung bekommt hier eine datierte Notiz. Sie ändert nie
eine veröffentlichte Prognose, results.csv oder symbols.csv, und ein geändertes Modell bekäme eine eigene Bilanz.

**Keine Anlageberatung.** Das sind historische Aufzeichnungen dessen, was die Prognose sagte und was eintrat. Sie
sagen nicht, ob du etwas kaufen oder verkaufen sollst, und vergangene Ergebnisse versprechen keine künftigen.
