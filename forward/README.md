# WeekBand forward tracker

[Deutsch weiter unten](#deutsch)

## English

There are two records. They belong to two different methods and are never merged or averaged.

| Record | Method | Forecasts from the closes of | State |
|--------|--------|------------------------------|-------|
| [v2/](v2) | the current script, `weekband_risk_tool.pine` | from 18 December 2026 (week of 21 December) | running |
| the files directly in this folder | the previous script, `legacy/weekband_risk_tool_v1.pine` | 4 and 11 December 2026 (scored) and 18 December 2026 (not scored) | closed |

**Change of the published indicator.** Added on 19 December 2026. From this date the script `weekband_risk_tool.pine`
computes the width of its ranges differently. Until then it used a linear model with two fixed factors, the same for
every symbol. Now it uses a volatility formula with published coefficients (Andersen, Bollerslev and Diebold, 2007),
scaled on the last 500 finished five-day windows of the symbol itself. The horizon (5 trading days), the two
ranges and their targets (68 % and 95 %) are the same.

The first record ends with the week up to the close of 18 December 2026, scored the day after. None of its forecast files
or results is changed. Its last forecast file, from the close of 18 December, had been published a few hours before the change. It
stays in this folder and is not scored into [results.csv](results.csv).

Why the change: in our own test the earlier method's typical range was too narrow on ten of the largest US stocks and
ETFs. Whether the new method does better from here on is what its record will show.

### Current record (v2)

**What is tracked.** Every week, at the close of the last trading day (Friday, or Thursday before a Friday holiday), the
5-day forecast of the current method for the same fixed list of 23 symbols as before ([symbols.csv](symbols.csv)). The
method was tested beforehand on ten symbols: SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, META and TSLA. Nine of them are
on the list (all but DIA). The other 14 symbols of the list were tested on past prices on 20 December 2026, after the first
forecast of this record. Judged as a group, they did not pass every check that the first ten passed
([VALIDATION.md](../VALIDATION.md)). WeekBand Lite still uses the previous method, so this record does not cover it.

**The forecasts.** [forecast.py](forecast.py) writes `v2/YYYY-MM-DD.csv` after the week's last close, one row per symbol,
from Yahoo Finance prices:
- `forecast_date`: the 5th trading day after that close. With a holiday in between it falls into the week after, and two
  forecasts can then share a day.
- `typical_low` to `typical_high`: the typical range, built to hold about 68 % of the closes on that day.
- `wide_low` to `wide_high`: the wide range, built to hold about 95 %.

A range uses nothing that happened after the close it starts from. The script refuses to write once the next week's first
session has opened, so a missed week stays missing and is never filled in later. The file is committed and pushed before
that session; a forecast file is never edited after it is published. A symbol needs 527 daily bars before the method gives
a range; until then its row has none. The chart uses TradingView's prices: where the two sources report a
different price for a day, the range differs a little too.

**How it is scored.** [score.py](score.py) runs after the 5th session (`uv run forward/score.py --strict v2`) and appends one row
per forecast to `v2/results.csv`, always against the ranges in that forecast's own file. The move is the change from the
first close to the close on the 5th trading day after it (`close_date`: `forecast_date`, or later if the exchange closed
unexpectedly), on dividend-adjusted prices, so a dividend paid in between counts as part of the move. Note of 20 December
2026: such a closure counts once its day is listed in score.py (`CLOSED`). Until then that week is not scored, because
missing quotes alone do not tell a closure from a gap at the price source. Note of 22 December 2026, before the first
result of this record: the same goes for a symbol that is no longer traded or has a new ticker. The week waits until that is
listed there too (`DELISTED`, `RENAMED`). If there is no price for the 5th session because trading ended before it or the
price source removed the history, the forecast gets no row, and that week does not count in the reviews below.

| Result | Meaning |
|--------|---------|
| inside typical | The close on `close_date` is inside the typical range |
| inside wide | Outside the typical range, inside the wide range |
| outside | Outside the wide range |

A close exactly on a boundary counts as inside. The targets are 68 % inside the typical range and 95 % inside the wide
range. Whether the ranges meet them is what this record is for. Rows are only appended: misses stay in the file forever.

**When the record is reviewed.** Set on 20 December 2026, before any week of this record was scored, and not changed
afterwards. A single week is never judged: the 23 prices often move together. There are two reviews, after the first 26
and after the first 52 scored weeks, counted from the forecasts of 18 December 2026. If the percentage inside either
range is outside these limits, the method is examined:

| After | Inside typical | Inside wide |
|-------|----------------|-------------|
| 26 weeks | 60 % to 76 % | 91 % to 99 % |
| 52 weeks | 62 % to 74 % | 92 % to 98 % |

Where the limits come from: the middle is the target, 68 % or 95 %, not a test result. The room on both sides is 8 and 4
points after 26 weeks, 6 and 3 points after 52. Only this room comes from past prices, from how much the weekly
percentages of these 23 symbols swing. That calculation assumes a method that meets its targets, so it says nothing
about how well the ranges really do. Even such a method would end up outside a limit by chance in about 8 of 100 cases,
both reviews taken together. Small misses can go unnoticed: a typical range that really holds 60 % of the closes would
end up outside its limits in about 8 of 10 cases, one that holds 64 % in only about 3 of 10. Percentages inside the
limits do not prove that the method is right.

How the percentages are calculated:
- A week counts as scored once `v2/results.csv` has a row for every symbol in that week's forecast file. Each review
  uses `v2/results.csv` from the first commit on main with at least 26 (then 52) such weeks, and the first 26 (then 52)
  of them by `forecast_from`. A week that was missed or never completed does not count, so the review comes later.
- Rows with the result `inside typical`, `inside wide` or `outside` count, rows with `no forecast` do not. The
  percentage inside the typical range is the `inside typical` rows divided by all counted rows. For the wide range it is
  `inside typical` plus `inside wide`, divided by the same number. Rows of the first record never count.
- Percentages are compared unrounded. One exactly on a limit is inside.

What happens next:
- Both percentages get a dated note here within 14 days of that commit, whether they are inside the limits or not. If
  the method is examined, the note later also says what was found and whether the method stays or changes.
- A review never edits a published forecast or `v2/results.csv`.
- A change to how the ranges are calculated, how a row is scored, where the prices come from or which symbols are
  tracked ends this record and starts a new one. If the record ends before a review, its percentages up to then still
  get a dated note here.
- One exception: a symbol that is no longer traded leaves the list and is not replaced. If only its ticker changes, it
  goes on under the new one. A forecast already published under the old ticker is then scored with the prices of the new
  one, and its row keeps the old ticker. Either way there is a dated note here.
- After 52 weeks the record goes on, but this rule has no further review.

### First record (closed)

This is the original description. On 19 December 2026 four things were changed in it: which script it belongs to, the
sentence about the two targets, how score.py is called, and the review rule, whose limits came from a backtest and are no
longer repeated here. The [unchanged original](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md)
stays readable.

**What is tracked.** Every week, at the close of the last trading day (Friday, or Thursday before a Friday holiday), WeekBand's 5-day forecast for a fixed list of 23 symbols:
SPY, QQQ, IWM and the 20 largest US companies by market cap on 4 December 2026 that WeekBand could forecast ([symbols.csv](symbols.csv); SpaceX and Anthropic were listed too recently).
The list does not change. If it ever has to, the change gets a dated note in that file.

**The forecasts.** `YYYY-MM-DD.csv` holds one row per symbol, made from that Friday's close:
- `forecast_date`: the 5th trading day after the Friday.
- `typical_low` to `typical_high`: the typical range, as the indicators draw it.
- `wide_low` to `wide_high`: the wide range.

The numbers come from the same calculation as the WeekBand indicators had on a daily chart until 19 December 2026, on
Yahoo Finance prices. The chart uses TradingView's prices, so a range can differ from the chart by a few cents (on 4
December 2026 by less than 0.01 % of the price). The file is committed before the next week's first session; the commit time shows that. A forecast file is never edited after it is published.

**How it is scored.** [score.py](score.py) ran after the 5th session and appended one row
per forecast to [results.csv](results.csv). The move is the change from the Friday close to the close on the
5th trading day after it (`close_date`: `forecast_date`, or later if the exchange closed unexpectedly), on dividend-adjusted prices (as in the indicators' own check), so a dividend paid in between counts
as part of the move.

| Result | Meaning |
|--------|---------|
| inside typical | The close on `close_date` is inside the typical range |
| inside wide | Outside the typical range, inside the wide range |
| outside | Outside the wide range |

A close exactly on a boundary counts as inside. The targets are 68 % inside the typical range
and 95 % inside the wide range. Whether the ranges meet them is what this record is for. Rows are only appended: misses stay in the file forever.

**When the record is reviewed.** The rule was set on 2026-12-12, before the second week was scored: a review after 26 and
after 52 scored weeks, with fixed limits. With two scored weeks it will never apply. Its wording and limits are in the
[version of 19 December 2026](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md).

### Candidate record

**Note of 19 December 2026.** The candidate is compared week by week with the first record. That record is closed, so no
further common weeks can arise and the comparison described below will not reach its 26 or 52 weeks.

**Note of 22 December 2026.** Everything on that branch outside its folder forward/candidate-earnings, such as the
descriptions, VALIDATION.md and the picture, is from before the change of method and describes the previous one. We no
longer use the figures there.

**Candidate record with earnings windows.** Added on 2026-12-18. From the close of 18 December 2026 a second forecast
for the same 23 symbols is recorded on the branch
[`candidate-earnings`](https://github.com/WeekBandTrade/WeekBand/tree/candidate-earnings) of this repository, in
its folder forward/candidate-earnings, which appears there with the first published week. The forecast files,
results.csv, symbols.csv, score.py and review rule of this main branch, above, are unchanged by it.

The candidate uses the main record's volatility forecast, prices and columns; only the factors that turn the forecast
into ranges differ. Each range runs from the last session close × exp(−h) to the last session close × exp(+h), where
h, the log half-width, is a factor times the forecast 5-session volatility, so the distance above the close is a
little larger than the distance below. Six factors (rounded here) replace the main record's two:

- `report`: a report date of the company falls on the forecast day or on one of the 5 following sessions: 1.77
  (typical) and 4.19 (wide);
- `no-report`: the stock had a report in the 400 days before the forecast day, but none falls in that window: 1.07 and
  2.36;
- `pooled`: no report in those 400 days: 1.12 and 2.57, the main record's factors, so the row equals the main
  record's. This case comes first: a stock without a report in those 400 days stays `pooled` even if a date is listed
  in its window. SPY, QQQ and IWM are never looked up and are always `pooled`.

A factor is the 68 % or 95 % point of past absolute 5-day log moves divided by the forecast 5-session volatility, over
the main record's past forecasts from 2014 to 2025. The `pooled` factors use all 300,079 of them. The `report` and
`no-report` factors use only the forecasts of stocks with a report in the 400 days before: 28,275 windows with a
report date in them and 269,655 without, sorted by the report dates as they were finally reported; the other 2,149
count only for the `pooled` factors.

Each file has the main record's columns plus `pair` (which factors were used) and `report_date`: the first report date
on or after the forecast day, as a New York date, as listed in Yahoo Finance's earnings calendar at the time of the
successful run that made the file (scheduled Saturday to Monday 12:45 Zurich time, or a later run by hand before the
cut-off); empty if none is listed. Whether a stock had a report in the 400 days before is read from the same answer. A
listed date can be an estimate; a date that moves later, or a report that comes late, is not corrected. A report date
that is not a trading day does not mark a window (it still counts for the 400 days), so `report_date` can show such a
date while a later date in the window makes the row `report`. A stock that reported recently and lists no next date
gets `no-report`. A run makes no file if the calendar's answer has a defect the job detects (no dated entry, a missing
or implausible date, or dates that do not show whether the stock reported in the 400 days before) or if the run fails;
a defect it cannot see, such as a missing past date, is not detected. A week's cut-off, 15 minutes before the next
session opens, is the latest time its push is handed to GitHub (which may record it a little later); a week not handed
over by then stays missing and is never filled in later; a run whose confirmation is lost may still have published its
file. Each file is committed before its cut-off and never edited afterwards. score.py on that branch scores the folder
by the same rules into its own results.csv (rows are only appended), on the main record's timing: for example, the
forecasts from the close of 18 December 2026 mature on Monday 28 December 2026, because 25 December is a holiday. Due
rows are scored by the run that publishes the next candidate week, so a skipped or missing week postpones them.

The published indicators do not use this earnings split.

How it came about: the rule was chosen on data up to 2021 and passed one test on 2022 to 25 November 2026, with the
final report dates and factors fitted on earlier data only. The frozen factors themselves have not been tested going
forward; that, with the report dates known in advance, is what this record is for.

**When the candidate record is reviewed.** Set on 2026-12-18, before any candidate week was scored, and not changed
afterwards. Only completed weeks present in both records count. A week counts once every row of both records for that
forecast day has its final result. The first 26 and the first 52 such weeks, in order of forecast day and counted from
the first candidate week, are used. Rows are matched by symbol and forecast day, and a row counts when both records have
a scored result for it (inside typical, inside wide or outside); each record's own result is used, and the two records'
price downloads can differ slightly. A pair in which either record has no forecast, or whose two rows do not have the
same `close_date`, is left out and listed in the review. Inside typical also counts as inside the wide range. For each
range and each record: the share of rows inside, in percent rounded to one decimal, and the mean interval score. For
half-width h (`typical_halfwidth_log` or `wide_halfwidth_log`) and 5-day log move m (`move_log`) the interval score is
2h + (2/α) · max(0, |m| − h), with α = 0.32 for the typical and α = 0.05 for the wide range; lower is better. After 26
common weeks the figures are only reported. After 52 common weeks the candidate counts as supported if both of its mean
interval scores are strictly lower than the main record's and both of its shares lie inside the first record's 52-week
limits, limits included (see the [version of 19 December 2026](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md));
otherwise it counts as not supported. The two mean interval scores are compared unrounded. The shares are compared
unrounded with those limits, the limits included; they are reported to one decimal. The comparison uses all common rows, although a stock has a report in its
window in only a few weeks a year, so it rests on few report windows and is noisy. A single week is never judged.

### Not advice

These are historical records of what the forecast said and what happened. They do not tell you
whether to buy or sell anything, and past results do not promise future ones.

## Deutsch

Es gibt zwei Bilanzen. Sie gehören zu zwei verschiedenen Methoden und werden nie zusammengezählt oder gemittelt.

| Bilanz | Methode | Prognosen von den Schlusskursen am | Stand |
|--------|---------|------------------------------------|-------|
| [v2/](v2) | das aktuelle Skript, `weekband_risk_tool.pine` | ab 18. Dezember 2026 (Woche vom 21. Dezember) | läuft |
| die Dateien direkt in diesem Ordner | das vorherige Skript, `legacy/weekband_risk_tool_v1.pine` | 4. und 11. Dezember 2026 (bewertet) und 18. Dezember 2026 (nicht bewertet) | abgeschlossen |

**Änderung am veröffentlichten Indikator.** Ergänzt am 19. Dezember 2026. Ab diesem Datum berechnet das Skript
`weekband_risk_tool.pine` die Breite seiner Bereiche anders. Bisher nutzte es ein lineares Modell mit zwei festen
Faktoren, für jedes Symbol dieselben. Jetzt nutzt es eine Volatilitätsformel mit veröffentlichten Koeffizienten
(Andersen, Bollerslev und Diebold, 2007), skaliert an den letzten 500 abgeschlossenen Fünf-Tage-Fenstern des Symbols
selbst. Der Zeitraum (5 Handelstage), die beiden Bereiche und ihre Ziele (68 % und 95 %) bleiben gleich.

Die erste Bilanz endet mit der Woche bis zum Schlusskurs am 18. Dezember 2026, bewertet am Tag danach. Keine ihrer Prognosedateien und keines
ihrer Ergebnisse wird geändert. Ihre letzte Prognosedatei, vom Schlusskurs am 18. Dezember, war wenige Stunden vor der
Änderung veröffentlicht worden. Sie bleibt in diesem Ordner und wird nicht in [results.csv](results.csv) bewertet.

Warum die Änderung: In unserem eigenen Test war der übliche Bereich der früheren Methode bei zehn der grössten US-Aktien
und ETFs zu schmal. Ob die neue Methode ab jetzt besser abschneidet, zeigt ihre Bilanz.

### Aktuelle Bilanz (v2)

**Was verfolgt wird.** Jede Woche, zum Schlusskurs am letzten Handelstag (Freitag, oder Donnerstag vor einem Feiertag am
Freitag), die 5-Tage-Prognose der aktuellen Methode für dieselbe feste Liste von 23 Symbolen wie bisher
([symbols.csv](symbols.csv)). Getestet wurde die Methode vorher auf zehn Symbolen: SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA,
AMZN, META und TSLA. Neun davon stehen auf der Liste (alle ausser DIA). Die anderen 14 Symbole der Liste wurden
am 20. Dezember 2026 an vergangenen Kursen getestet, nach der ersten Prognose dieser Bilanz. Als Gruppe haben sie nicht jede
Prüfung bestanden, die die ersten zehn bestanden haben ([VALIDATION.md](../VALIDATION.md)). WeekBand Lite nutzt weiterhin die
vorherige Methode, diese Bilanz gilt also nicht für Lite.

**Die Prognosen.** [forecast.py](forecast.py) schreibt nach dem letzten Schlusskurs der Woche `v2/JJJJ-MM-TT.csv`, eine
Zeile pro Symbol, mit Kursen von Yahoo Finance:
- `forecast_date`: der 5. Handelstag nach diesem Schlusskurs. Liegt ein Feiertag dazwischen, fällt er in die Woche danach,
  und zwei Prognosen können sich dann einen Tag teilen.
- `typical_low` bis `typical_high`: der übliche Bereich, gebaut, um etwa 68 % der Schlusskurse an diesem Tag zu halten.
- `wide_low` bis `wide_high`: der weite Bereich, gebaut für etwa 95 %.

Ein Bereich nutzt nichts, was nach seinem Ausgangs-Schlusskurs geschah. Das Skript schreibt nichts mehr, sobald die
erste Sitzung der nächsten Woche eröffnet hat; eine verpasste Woche fehlt also und wird nie nachgetragen. Die Datei wird
vor dieser Sitzung eingecheckt und hochgeladen und danach nie mehr geändert. Ein Symbol braucht 527
Tagesbalken, bevor die Methode einen Bereich angibt; bis dahin hat seine Zeile keinen. Der Chart rechnet mit den Kursen
von TradingView: Wo die beiden Quellen für einen Tag verschiedene Kurse melden, weicht auch der Bereich etwas ab.

**Wie bewertet wird.** [score.py](score.py) läuft nach dem 5. Handelstag (`uv run forward/score.py --strict v2`) und hängt pro
Prognose eine Zeile an `v2/results.csv` an, immer gemessen an den Bereichen in der Datei dieser Prognose. Die Bewegung
ist die Veränderung vom ersten Schlusskurs zum Schlusskurs am 5. Handelstag danach (`close_date`: `forecast_date`, oder
später, falls die Börse unerwartet geschlossen war), auf dividendenbereinigten Kursen; eine Dividende dazwischen zählt
also zur Bewegung. Notiz vom 20. Dezember
2026: Eine solche Schliessung zählt, sobald ihr Tag in score.py eingetragen ist (`CLOSED`). Bis dahin wird die Woche nicht
bewertet, denn fehlende Kurse allein unterscheiden eine Schliessung nicht von einer Lücke bei der Kursquelle. Notiz vom
22. Dezember 2026, vor dem ersten Ergebnis dieser Aufzeichnung: Dasselbe gilt für ein Symbol, das nicht mehr gehandelt wird
oder einen neuen Ticker hat. Die Woche wartet, bis auch das dort eingetragen ist (`DELISTED`, `RENAMED`). Gibt es für den
5. Handelstag keinen Kurs, weil der Handel vorher endete oder die Kursquelle die Kurse gelöscht hat, bekommt die Prognose
keine Zeile, und die Woche zählt bei den Prüfungen unten nicht mit.

| Ergebnis | Bedeutung |
|----------|-----------|
| inside typical | Der Schlusskurs am `close_date` liegt im üblichen Bereich |
| inside wide | Ausserhalb des üblichen, aber im weiten Bereich |
| outside | Ausserhalb des weiten Bereichs |

Ein Schlusskurs genau auf einer Grenze zählt als innerhalb. Die Ziele sind 68 % im üblichen und 95 % im weiten Bereich.
Ob die Bereiche sie erreichen, soll diese Bilanz zeigen. Zeilen werden nur angehängt: Fehltreffer bleiben für immer stehen.

**Wann die Bilanz geprüft wird.** Festgelegt am 20. Dezember 2026, bevor eine Woche dieser Bilanz bewertet war, und
danach nicht mehr geändert. Eine einzelne Woche wird nie beurteilt: Die 23 Kurse bewegen sich oft gemeinsam. Es gibt
zwei Prüfungen, nach den ersten 26 und nach den ersten 52 bewerteten Wochen, gezählt ab den Prognosen vom 18. Dezember
2026. Liegt der Anteil in einem der beiden Bereiche ausserhalb dieser Grenzen, wird die Methode untersucht:

| Nach | Im üblichen Bereich | Im weiten Bereich |
|------|---------------------|-------------------|
| 26 Wochen | 60 % bis 76 % | 91 % bis 99 % |
| 52 Wochen | 62 % bis 74 % | 92 % bis 98 % |

Woher die Grenzen kommen: Die Mitte ist das Ziel, 68 % oder 95 %, kein Testergebnis. Der Spielraum auf beiden Seiten
beträgt 8 und 4 Punkte nach 26 Wochen, 6 und 3 Punkte nach 52. Nur er stammt aus vergangenen Kursen, nämlich daraus, wie
stark die Wochenanteile dieser 23 Symbole schwanken. Diese Rechnung geht von einer Methode aus, die ihre Ziele erreicht.
Sie sagt also nichts darüber, wie gut die Bereiche wirklich sind. Auch eine solche Methode läge in etwa 8 von 100 Fällen
zufällig ausserhalb einer Grenze, beide Prüfungen zusammengenommen. Kleine Abweichungen können unbemerkt bleiben: Ein
üblicher Bereich, der in Wirklichkeit 60 % der Schlusskurse enthält, läge in etwa 8 von 10 Fällen ausserhalb seiner
Grenzen, einer mit 64 % nur in etwa 3 von 10. Anteile innerhalb der Grenzen beweisen nicht, dass die Methode stimmt.

So wird gezählt:
- Eine Woche zählt als bewertet, sobald in `v2/results.csv` für jedes Symbol aus der Prognosedatei dieser Woche eine
  Zeile steht. Jede Prüfung nutzt `v2/results.csv` aus dem ersten Commit auf main mit mindestens 26 (dann 52) solchen
  Wochen, und davon die ersten 26 (dann 52) nach `forecast_from`. Eine verpasste oder nie vollständig bewertete Woche
  zählt nicht, die Prüfung kommt dann später.
- Zeilen mit dem Ergebnis `inside typical`, `inside wide` oder `outside` zählen, Zeilen mit `no forecast` nicht. Der
  Anteil im üblichen Bereich sind die Zeilen mit `inside typical`, geteilt durch alle gezählten Zeilen. Der Anteil im
  weiten Bereich ist `inside typical` plus `inside wide`, geteilt durch dieselbe Zahl. Zeilen der ersten Bilanz zählen
  nie.
- Verglichen wird ungerundet. Ein Anteil genau auf einer Grenze liegt innerhalb.

Was danach passiert:
- Beide Anteile bekommen hier innerhalb von 14 Tagen nach diesem Commit eine datierte Notiz, egal ob sie innerhalb der
  Grenzen liegen oder nicht. Wird die Methode untersucht, steht in der Notiz später auch, was gefunden wurde und ob die
  Methode bleibt oder sich ändert.
- Eine Prüfung ändert nie eine veröffentlichte Prognose oder `v2/results.csv`.
- Ändert sich, wie die Bereiche berechnet werden, wie eine Zeile bewertet wird, woher die Kurse kommen oder welche
  Symbole verfolgt werden, endet diese Bilanz und eine neue beginnt. Endet sie vor einer Prüfung, bekommen ihre Anteile
  bis dahin trotzdem hier eine datierte Notiz.
- Eine Ausnahme: Ein Symbol, das nicht mehr gehandelt wird, fällt aus der Liste und wird nicht ersetzt. Ändert sich nur
  sein Kürzel, läuft es unter dem neuen weiter. Eine schon unter dem alten Kürzel veröffentlichte Prognose wird dann mit
  den Kursen des neuen bewertet, und ihre Zeile behält das alte Kürzel. Beides bekommt hier eine datierte Notiz.
- Nach 52 Wochen läuft die Bilanz weiter, diese Regel sieht aber keine weitere Prüfung vor.

### Erste Bilanz (abgeschlossen)

Das ist die ursprüngliche Beschreibung. Am 19. Dezember 2026 wurden darin vier Dinge geändert: zu welchem Skript sie
gehört, der Satz über die beiden Ziele, der Aufruf von score.py und die Prüfregel, deren Grenzen aus einem Backtest
stammten und hier nicht mehr wiederholt werden. Das [unveränderte Original](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md)
bleibt lesbar.

**Was verfolgt wird.** Jede Woche, zum Schlusskurs am letzten Handelstag (Freitag, oder Donnerstag vor einem Feiertag am Freitag), die 5-Tage-Prognose von WeekBand für eine feste Liste
von 23 Symbolen: SPY, QQQ, IWM und die 20 grössten US-Unternehmen nach Börsenwert am 4. Dezember 2026, für die WeekBand eine Prognose hat
([symbols.csv](symbols.csv); SpaceX und Anthropic sind zu kurz an der Börse). Die Liste ändert sich nicht. Muss sie je geändert werden, steht in der Datei eine
datierte Notiz dazu.

**Die Prognosen.** `JJJJ-MM-TT.csv` enthält eine Zeile pro Symbol, ausgehend vom Schlusskurs an diesem Freitag:
- `forecast_date`: der 5. Handelstag nach dem Freitag.
- `typical_low` bis `typical_high`: der übliche Bereich, wie ihn die Indikatoren zeichnen.
- `wide_low` bis `wide_high`: der weite Bereich.

Die Zahlen stammen aus derselben Berechnung, die die WeekBand-Indikatoren bis zum 19. Dezember 2026 auf einem Tageschart
nutzten, mit Kursen von Yahoo Finance. Der Chart rechnet mit den Kursen von TradingView, ein Bereich kann daher um ein
paar Cent vom Chart abweichen
(am 4. Dezember 2026 um weniger als 0,01 % des Kurses). Die Datei wird vor dem ersten Handelstag der neuen Woche
eingecheckt; die Commit-Zeit belegt das. Eine veröffentlichte Prognosedatei wird
nie mehr geändert.

**Wie bewertet wird.** [score.py](score.py) lief nach dem 5. Handelstag und hängte pro
Prognose eine Zeile an [results.csv](results.csv) an. Die Bewegung ist die Veränderung vom Schlusskurs am Freitag zum
Schlusskurs am 5. Handelstag danach (`close_date`: `forecast_date`, oder später, falls die Börse unerwartet
geschlossen war), auf dividendenbereinigten Kursen (wie in der eigenen Prüfung der Indikatoren); eine
Dividende dazwischen zählt also zur Bewegung.

| Ergebnis | Bedeutung |
|----------|-----------|
| inside typical | Der Schlusskurs am `close_date` liegt im üblichen Bereich |
| inside wide | Ausserhalb des üblichen, aber im weiten Bereich |
| outside | Ausserhalb des weiten Bereichs |

Ein Schlusskurs genau auf einer Grenze zählt als innerhalb. Die Ziele sind 68 % im üblichen
und 95 % im weiten Bereich. Ob die Bereiche sie erreichen, soll diese Bilanz zeigen. Zeilen werden nur angehängt: Fehltreffer bleiben für immer stehen.

**Wann die Bilanz geprüft wird.** Die Regel wurde am 12.12.2026 festgelegt, bevor die zweite Woche bewertet war: eine
Prüfung nach 26 und nach 52 bewerteten Wochen, mit festen Grenzen. Mit zwei bewerteten Wochen kommt sie nie zum Zug. Ihr
Wortlaut und ihre Grenzen stehen in der [Fassung vom 19. Dezember 2026](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md).

### Kandidat

**Hinweis vom 19. Dezember 2026.** Der Kandidat wird Woche für Woche mit der ersten Bilanz verglichen. Diese ist
abgeschlossen; es entstehen also keine weiteren gemeinsamen Wochen, und der unten beschriebene Vergleich erreicht seine 26
oder 52 Wochen nicht.

**Hinweis vom 22. Dezember 2026.** Alles auf diesem Branch ausserhalb des Ordners forward/candidate-earnings, etwa die
Beschreibungen, VALIDATION.md und das Bild, stammt aus der Zeit vor dem Methodenwechsel und beschreibt die frühere
Methode. Die Zahlen dort verwenden wir nicht mehr.

**Kandidat mit Berichtsfenstern.** Ergänzt am 18.12.2026. Ab dem Schlusskurs vom 18. Dezember 2026 wird für dieselben
23 Symbole eine zweite Prognose aufgezeichnet, im Branch
[`candidate-earnings`](https://github.com/WeekBandTrade/WeekBand/tree/candidate-earnings) dieses Repositorys,
dort im Ordner forward/candidate-earnings, der mit der ersten veröffentlichten Woche erscheint. Die
Prognosedateien, results.csv, symbols.csv, score.py und die Prüfregel dieses Hauptbranches, oben, bleiben
dadurch unverändert.

Der Kandidat nutzt die Volatilitätsprognose, die Kurse und die Spalten der Hauptbilanz; nur die Faktoren, die aus der
Prognose Bereiche machen, sind andere. Jeder Bereich reicht vom Schlusskurs der letzten Sitzung × exp(−h) bis zum
Schlusskurs der letzten Sitzung × exp(+h); dabei ist h, die halbe logarithmische Breite, ein Faktor mal die
prognostizierte Volatilität über 5 Handelstage. Der Abstand nach oben ist daher etwas grösser als der nach unten.
Sechs Faktoren (hier gerundet) ersetzen die zwei der Hauptbilanz:

- `report`: ein Berichtsdatum des Unternehmens fällt auf den Prognosetag oder einen der 5 folgenden Handelstage: 1,77
  (üblich) und 4,19 (weit);
- `no-report`: die Aktie hatte in den 400 Tagen vor dem Prognosetag einen Bericht, im Fenster liegt aber keiner: 1,07
  und 2,36;
- `pooled`: kein Bericht in diesen 400 Tagen: 1,12 und 2,57, die Faktoren der Hauptbilanz; die Zeile gleicht dann der
  Hauptbilanz. Dieser Fall geht vor: Eine Aktie ohne Bericht in diesen 400 Tagen bleibt `pooled`, auch wenn in ihrem
  Fenster ein Datum steht. Für SPY, QQQ und IWM wird nie nachgeschaut, sie sind immer `pooled`.

Ein Faktor ist der 68-%- bzw. 95-%-Punkt vergangener absoluter logarithmischer 5-Tage-Bewegungen, geteilt durch die
prognostizierte Volatilität über 5 Handelstage, auf den früheren Prognosen der Hauptbilanz von 2014 bis 2025. Die
Faktoren von `pooled` nutzen alle 300'079. Die Faktoren von `report` und `no-report` nutzen nur die Prognosen von
Aktien mit einem Bericht in den 400 Tagen davor: 28'275 Fenster mit einem Berichtsdatum darin und 269'655 ohne,
zugeordnet nach den endgültig gemeldeten Berichtsdaten; die übrigen 2'149 zählen nur für die Faktoren von `pooled`.

Jede Datei hat die Spalten der Hauptbilanz und dazu `pair` (welche Faktoren galten) und `report_date`: das erste
Berichtsdatum am oder nach dem Prognosetag, als New Yorker Datum, wie es im Berichtskalender von Yahoo Finance beim
erfolgreichen Lauf stand, der die Datei erstellt hat (geplant Samstag bis Montag 12:45 Zürcher Zeit, oder ein späterer
Lauf von Hand vor dem Stichzeitpunkt); leer, wenn keines eingetragen ist. Ob eine Aktie in den 400 Tagen davor einen
Bericht hatte, stammt aus derselben Antwort. Ein eingetragenes Datum kann eine Schätzung sein; ein später verschobenes
Datum oder ein verspäteter Bericht wird nicht korrigiert. Ein Berichtsdatum, das kein Handelstag ist, markiert kein
Fenster (für die 400 Tage zählt es trotzdem); `report_date` kann daher ein solches Datum zeigen, während ein späteres
Datum im Fenster die Zeile zu `report` macht. Eine Aktie, die kürzlich berichtet hat und kein nächstes Datum nennt,
bekommt `no-report`. Ein Lauf erstellt keine Datei, wenn die Antwort des Kalenders einen Fehler hat, den der Job
erkennt (kein datierter Eintrag, ein fehlendes oder unplausibles Datum, oder Daten, die nicht zeigen, ob die Aktie in
den 400 Tagen davor berichtet hat), oder wenn der Lauf scheitert; einen Fehler, den er nicht sehen kann, etwa ein
fehlendes vergangenes Datum, erkennt er nicht. Der Stichzeitpunkt einer Woche, 15 Minuten vor der Eröffnung der nächsten
Sitzung, ist der späteste Zeitpunkt, zu dem ihr Push an GitHub übergeben wird (GitHub kann ihn etwas später verbuchen);
eine bis dahin nicht übergebene Woche fehlt und wird nie nachgetragen; ein Lauf, dessen Bestätigung verloren ging, kann
seine Datei trotzdem veröffentlicht haben. Jede Datei wird vor ihrem Stichzeitpunkt eingecheckt und danach nie mehr
geändert. score.py in diesem Branch bewertet den Ordner nach denselben Regeln in eine eigene results.csv (Zeilen werden
nur angehängt), im Takt der Hauptbilanz: Zum Beispiel sind die Prognosen vom Schlusskurs des 18. Dezember 2026 erst am
Montag, 28. Dezember 2026 fällig, weil der 25. Dezember ein Feiertag ist. Fällige Zeilen bewertet der Lauf, der die
nächste Kandidatenwoche veröffentlicht; eine ausgelassene oder fehlende Woche verschiebt sie.

Die veröffentlichten Indikatoren verwenden diese Aufteilung nach Berichten nicht.

Wie es dazu kam: Die Regel wurde auf Daten bis 2021 gewählt und hat einen Test auf 2022 bis 25. November 2026
bestanden, mit den endgültigen Berichtsdaten und mit Faktoren, die nur auf früheren Daten bestimmt wurden. Die
eingefrorenen Faktoren selbst sind vorwärts nicht getestet; das, zusammen mit den im Voraus bekannten Berichtsdaten,
soll diese Bilanz zeigen.

**Wann der Kandidat geprüft wird.** Festgelegt am 18.12.2026, bevor eine Kandidatenwoche bewertet war, und danach
nicht mehr geändert. Es zählen nur abgeschlossene Wochen, die in beiden Bilanzen vorkommen. Eine Woche zählt, sobald
jede Zeile beider Bilanzen für diesen Prognosetag ihr endgültiges Ergebnis hat. Verwendet werden die ersten 26 und die
ersten 52 solchen Wochen, in der Reihenfolge der Prognosetage und gezählt ab der ersten Kandidatenwoche. Zeilen werden
über Symbol und Prognosetag zugeordnet, und eine Zeile zählt, wenn beide Bilanzen für sie ein bewertetes Ergebnis haben
(inside typical, inside wide oder outside); es gilt das eigene Ergebnis jeder Bilanz, und die Kursabfragen der beiden
Bilanzen können leicht voneinander abweichen. Ein Paar, bei dem eine der beiden Bilanzen keine Prognose hat oder dessen
zwei Zeilen nicht dasselbe `close_date` haben, wird weggelassen und in der Prüfung aufgeführt. Inside typical zählt auch
als innerhalb des weiten Bereichs. Für jeden Bereich und jede Bilanz: der Anteil der Zeilen innerhalb, in Prozent auf
eine Nachkommastelle gerundet, und der mittlere Intervall-Score. Für die halbe Breite h (`typical_halfwidth_log` oder
`wide_halfwidth_log`) und die logarithmische 5-Tage-Bewegung m (`move_log`) ist der Intervall-Score
2h + (2/α) · max(0, |m| − h), mit α = 0,32 für den üblichen und α = 0,05 für den weiten Bereich; kleiner ist besser.
Nach 26 gemeinsamen Wochen werden die Zahlen nur berichtet. Nach 52 gemeinsamen Wochen gilt der Kandidat als gestützt,
wenn seine beiden mittleren Intervall-Scores echt kleiner sind als die der Hauptbilanz und seine beiden Anteile
innerhalb der 52-Wochen-Grenzen der ersten Bilanz liegen, Grenzen eingeschlossen (siehe die
[Fassung vom 19. Dezember 2026](https://github.com/WeekBandTrade/WeekBand/blob/39b7ce1f8549520062bc40b304d5b61edd37acf5/forward/README.md));
sonst gilt er als nicht gestützt. Die beiden mittleren Intervall-Scores werden ungerundet verglichen. Die Anteile werden
ungerundet mit diesen Grenzen verglichen, Grenzen eingeschlossen; berichtet werden sie auf eine Nachkommastelle. Der Vergleich nutzt alle gemeinsamen Zeilen, obwohl eine Aktie nur in wenigen Wochen im Jahr einen
Bericht im Fenster hat; er stützt sich also auf wenige Berichtsfenster und ist verrauscht. Eine einzelne Woche wird nie
beurteilt.

### Keine Anlageberatung

Das sind historische Aufzeichnungen dessen, was die Prognose sagte und was eintrat. Sie
sagen nicht, ob du etwas kaufen oder verkaufen sollst, und vergangene Ergebnisse versprechen keine künftigen.
