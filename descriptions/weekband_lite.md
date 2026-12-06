# WeekBand Lite

## English (TradingView)

The text in TradingView's markup. WeekBand Lite is not published on TradingView.

```text
WeekBand Lite draws a range for the coming 5 trading days around the last daily close. It is the small version of a larger risk tool: same model, same bands, fewer elements on the chart. It does not tell you when to buy or sell, and it does not predict direction.

[b]What you see[/b]

[list]
[*]Typical range and wide range. Two bands for the coming 5 trading days. The typical range (±1σ) is sized so that the close 5 days later was inside it about 68 % of the time in the test below, the wide range (±2σ) about 95 %. The dashed lines are today's ranges, drawn 5 bars ahead. The ranges are about that closing price, not about the way there: within the 5 days the price reaches an edge more often than it closes outside it (figures below). A label under them gives the date of the close the forecast belongs to, and says so when it is out of date.
[*]Bands on past bars. The solid bands are the ranges that were made 5 bars earlier, drawn on the bar where their 5 days end, so every past close can be compared with the range given for it. They are shifted on purpose.
[*]Band audit table. For the symbol on your chart and its last 250 daily bars: how often the close 5 bars later was inside each range, and how often a daily low reached the lower edge of the typical range. Poor numbers are shown like good ones.
[*]Swings compared with the symbol's own last 3 years (lower than normal, normal, higher, much higher), also as background colour outside the plain Simple view, and a note when earnings fall inside the 5-day window ("The range may be too narrow"); a stock without a known date says so in grey.
[/list]

The Simple view (default) keeps the chart light: the typical range only, a short audit table with three lines (the two measured shares and, in grey, how many of the 250 days come from years the model learned from: on those days it is checked against prices it already knew, and the line goes away once all 250 days are newer), no background colour. "Simple + full chart" and the Standard view show everything. The small table sits at the top right; "Table position" in the settings moves it.

[b]What the full version has and this one does not[/b]

A position size for your own stop, a line for that stop, a table with all numbers, a watchlist and alerts. Forecast and bands are the same in both, so one of the two on a chart is enough. This one draws less.

The traffic light, a pre-trade risk check, is held back until it passes our internal test.

[b]How it works[/b]

A linear model turns 20 inputs from daily bars (returns, volatility over several windows, RSI, volume, distance from moving averages, range volatility, SPY returns, VIX level and change) into a forecast of the volatility of the next 5 trading days. Half width of a band = k × forecast volatility × √(5/252), in log price, with k = 1.119 for the typical range and 2.570 for the wide range, both measured on forecasts for years the model had not been fitted on (2014 to 2025). The model was fitted on daily data of 100 large US stocks from 2011 to 2025. Its numbers are fixed in the script and refitted once a year; after an update the bands on past bars are recalculated. Bands on bars up to 2025 are drawn faint because the model was fitted on those years.

The source code is open: every statement here about how the script calculates can be checked in the code, and the audit table shows how the bands did on your own symbol.

[b]What was tested[/b]

[list]
[*]100 large US stocks, 2015 to 2026, 298,337 five-day windows, each year forecast by a model fitted on earlier years only: the close 5 days later was inside the typical range in 67.5 % of windows and inside the wide range in 94.8 %. By year: 64.7 % (2018) to 72.8 % (2015) for the typical range.
[*]Symbols the model was never fitted on: 49 other US stocks 68.4 % and 95.2 %; SPY, QQQ and IWM 67.7 % and 96.4 %; ten large crypto coins 70.1 % and 93.4 %. Crypto passed this test, but the script shows it as not validated: it trades every day, so 5 daily bars are not a trading week.
[*]A daily low reached the lower edge of the typical range within the 5 days in 30.3 % of windows (100 stocks, 2015 to 2025). A stop on the edge is not safe from ordinary movement. This is a measured frequency, not a probability for your trade.
[*]On a single stock, nine in ten readings over 250 windows lay between 58.4 % and 76.4 % for the typical range and between 90.4 % and 98.4 % for the wide range. The audit table shows these ranges.
[*]Bands from the plain 20-day volatility, calibrated the same way, covered 67.9 % and 95.1 %. The figures show that the bands are sized about right on average, not that this model beats a simpler one.
[/list]

These figures were measured on Yahoo daily data, 2015–2026, adjusted for splits and dividends. The stocks were large when picked, which flatters the figures somewhat.

[b]Left out after testing[/b]

A table of stop-hit probabilities was tested on 2022 to 2026 against criteria fixed beforehand and failed (at 5 days off by up to 4.4 percentage points for stocks, 3.0 allowed). It is not in the script, and the script shows no probability of a stop being hit.

[b]How to use it[/b]

[list=1]
[*]Open a daily chart (1D) with candles, bars or a line: a US-listed stock, or SPY, QQQ or IWM.
[*]Read the typical range and its end date on the left of the chart.
[*]Then read the audit table to see how the bands did on this symbol.
[/list]

Language: the Simple view can be switched to German. Every German text is the translation of the English text shown with Language set to English; the input names carry both languages.

[b]Limits[/b]

[list]
[*]Closed daily bars only. Nothing is calculated from the bar still trading and no value changes after its bar has closed. When we checked, TradingView confirmed a daily bar some time after the close and before the next open, so a day's values can appear late.
[*]Data requests: SPY and the chart's symbol without lookahead; the VIX with lookahead and an offset of at least one bar, which returns finished VIX days only.
[*]Standard daily charts only; elsewhere it shows a note and calculates nothing.
[*]Validated for this beta are daily charts of US-listed stocks and of SPY, QQQ and IWM. On everything else (other ETFs, crypto, forex, non-US stocks, futures, indices) the model still calculates wherever it has its inputs, and the script shows "Not validated on this symbol" with its numbers, without status colours: no background colour, and its warnings in grey. Treat them as untested. Crypto gets a note of its own: it trades every day, so 5 daily bars are not a trading week. No volume, no forecast.
[*]Earnings are flagged, not modelled: a move on a report can be much larger than the ranges. The flag looks 8 calendar days ahead and uses the date known today. ETFs have no date.
[*]Gaps: a stop can be filled worse than its price.
[*]The last 1,500 daily bars are calculated. A symbol needs 200 daily bars before the first forecast.
[*]Model and audit table use dividend-adjusted prices whatever the chart's setting; the lines are drawn on the chart's prices.
[*]TradingView's data differ from the Yahoo data of the test. Past coverage does not guarantee future coverage.
[/list]

For information and education only. Not investment advice and not a recommendation to buy or sell anything. Trading can lose more than the stop distance. You are responsible for your own decisions and position sizes.
```

## Deutsch

**WeekBand Lite** zeichnet um den letzten Tagesschlusskurs einen Bereich für die kommenden 5 Handelstage. Es ist die kleine Ausgabe des WeekBand Risk Tool: gleiches Modell, gleiche Bänder, weniger Elemente im Chart. Es sagt nicht, wann du kaufen oder verkaufen sollst, und es sagt keine Richtung voraus.

### Was du siehst

- **Üblicher und weiter Bereich.** Zwei Bänder für die kommenden 5 Handelstage. Der übliche Bereich (±1σ) ist so bemessen, dass der Schlusskurs 5 Tage später im Test in etwa 68 % der Fälle darin lag, der weite (±2σ) in etwa 95 %. Gestrichelt: die heutigen Bereiche, 5 Balken nach vorn. Die Bereiche gelten für diesen Schlusskurs, nicht für den Weg dorthin: Innerhalb der 5 Tage erreicht der Kurs eine Grenze öfter, als er ausserhalb schliesst (Zahlen unten). Ein Etikett darunter nennt das Datum des Schlusskurses, zu dem die Prognose gehört, und sagt es, wenn sie veraltet ist.
- **Bänder auf vergangenen Balken.** Die durchgezogenen Bänder wurden 5 Balken vorher berechnet und stehen auf dem Balken, an dem ihre 5 Tage enden. Sie sind absichtlich verschoben.
- **Band-Prüftabelle.** Für das Symbol im Chart und seine letzten 250 Tagesbalken: wie oft der Schlusskurs 5 Balken später im Bereich lag und wie oft ein Tagestief die untere Grenze erreichte. Schlechte Zahlen stehen da wie gute.
- **Schwankung im 3-Jahres-Vergleich** des Symbols, auch als Hintergrundfarbe (ausser in der schlichten einfachen Ansicht), und ein Hinweis, wenn Quartalszahlen in das 5-Tage-Fenster fallen («Der Bereich kann zu eng sein»); bei einer Aktie ohne bekannten Termin steht das in Grau da.

Die einfache Ansicht (Voreinstellung) hält den Chart leicht: nur der übliche Bereich, eine kurze Prüftabelle mit drei Zeilen (die zwei gemessenen Anteile und, in Grau, wie viele der 250 Tage aus Jahren stammen, aus denen das Modell gelernt hat: An diesen Tagen wird es an Kursen geprüft, die es schon kannte, und die Zeile verschwindet, sobald alle 250 Tage neuer sind), keine Hintergrundfarbe. «Simple + full chart» und die Standardansicht zeigen alles. Die kleine Tabelle steht oben rechts; «Table position» in den Einstellungen verschiebt sie.

### Was das Risk Tool mehr hat

Eine Positionsgrösse für deinen eigenen Stopp, eine Linie für diesen Stopp, eine Tabelle mit allen Zahlen, eine Watchlist und Alarme. Prognose und Bänder sind in beiden gleich; eines der beiden pro Chart genügt. Lite zeichnet weniger.

Die Ampel, ein Risiko-Check vor dem Trade, ist zurückgestellt, bis sie unseren internen Test besteht.

### Wie es rechnet

Ein lineares Modell macht aus 20 Eingaben aus Tagesbalken (Renditen, Volatilität über mehrere Zeiträume, RSI, Volumen, Abstand zu gleitenden Durchschnitten, Spannen-Volatilität, SPY-Renditen, VIX-Stand und -Veränderung) eine Prognose der Volatilität der nächsten 5 Handelstage. Halbe Bandbreite = k × prognostizierte Volatilität × √(5/252), im logarithmierten Kurs, mit k = 1,119 und 2,570, beide gemessen an Prognosen für Jahre, auf denen das Modell nicht angepasst war (2014 bis 2025). Angepasst wurde es mit Tagesdaten von 100 grossen US-Aktien von 2011 bis 2025. Die Zahlen stehen fest im Skript und werden einmal im Jahr neu angepasst; danach werden die Bänder auf vergangenen Balken neu berechnet. Bänder auf Balken bis 2025 sind blasser, weil das Modell mit diesen Jahren angepasst wurde.

Der Quellcode ist offen: Jede Aussage hier darüber, wie das Skript rechnet, lässt sich im Code nachprüfen, und die Prüftabelle zeigt, wie die Bänder bei deinem Symbol abgeschnitten haben.

### Was getestet wurde

- 100 grosse US-Aktien, 2015 bis 2026, 298'337 Fünf-Tage-Fenster, jedes Jahr von einem Modell prognostiziert, das nur mit früheren Jahren angepasst war: Der Schlusskurs 5 Tage später lag in 67,5 % der Fenster im üblichen und in 94,8 % im weiten Bereich. Je nach Jahr 64,7 % (2018) bis 72,8 % (2015) für den üblichen Bereich.
- Symbole, mit denen das Modell nie angepasst wurde: 49 weitere US-Aktien 68,4 % und 95,2 %; SPY, QQQ und IWM 67,7 % und 96,4 %; zehn grosse Kryptowährungen 70,1 % und 93,4 %. Krypto hat diesen Test bestanden, das Skript zeigt es aber als nicht validiert: Es wird jeden Tag gehandelt, 5 Tagesbalken sind also keine Handelswoche.
- In 30,3 % der Fenster erreichte ein Tagestief innerhalb der 5 Tage die untere Grenze des üblichen Bereichs (100 Aktien, 2015 bis 2025). Ein Stopp an der Grenze ist vor gewöhnlichen Schwankungen nicht sicher. Das ist eine gemessene Häufigkeit, keine Wahrscheinlichkeit für deinen Trade.
- Bei einer einzelnen Aktie lagen neun von zehn Messungen über 250 Fenster zwischen 58,4 % und 76,4 % für den üblichen und zwischen 90,4 % und 98,4 % für den weiten Bereich. Die Prüftabelle zeigt diese Bereiche.
- Bänder aus der gewöhnlichen 20-Tage-Volatilität, gleich kalibriert, deckten 67,9 % und 95,1 % ab. Die Zahlen zeigen, dass die Bänder im Schnitt etwa richtig bemessen sind, nicht dass dieses Modell ein einfacheres schlägt.

Diese Zahlen wurden mit Yahoo-Tagesdaten gemessen, 2015–2026, bereinigt um Splits und Dividenden. Die Aktien waren bei der Auswahl gross, was die Zahlen etwas schönt.

### Nach dem Test weggelassen

Eine Tabelle mit Stopp-Wahrscheinlichkeiten wurde an 2022 bis 2026 mit vorher festgelegten Kriterien getestet und ist durchgefallen (bei 5 Tagen für Aktien um bis zu 4,4 Prozentpunkte daneben, erlaubt waren 3,0). Sie ist nicht im Skript, und das Skript zeigt keine Wahrscheinlichkeit, dass ein Stopp erreicht wird.

### Grenzen

- Nur abgeschlossene Tagesbalken. Aus dem laufenden Balken wird nichts berechnet, und kein Wert ändert sich, nachdem sein Balken geschlossen hat. Bei unserer Prüfung bestätigte TradingView einen Tagesbalken erst einige Zeit nach Börsenschluss; die Werte eines Tages können deshalb verspätet erscheinen.
- Nur gewöhnliche Tagescharts; sonst zeigt es einen Hinweis und rechnet nichts.
- Validiert sind für diese Beta Tagescharts von in den USA kotierten Aktien sowie von SPY, QQQ und IWM. Bei allem anderen (andere ETFs, Krypto, Forex, Nicht-US-Aktien, Futures, Indizes) rechnet das Modell weiter, wo es seine Eingaben hat, und das Skript zeigt «Auf diesem Symbol nicht validiert» und seine Zahlen, aber ohne Statusfarben: keine Hintergrundfarbe, und seine Warnungen in Grau. Behandle sie als ungetestet. Krypto bekommt einen eigenen Hinweis: Es wird jeden Tag gehandelt, 5 Tagesbalken sind also keine Handelswoche. Ohne Volumen keine Prognose.
- Quartalszahlen werden markiert, nicht eingerechnet: Die Bewegung kann dann viel grösser sein als die Bereiche. Die Markierung schaut 8 Kalendertage voraus und nutzt den heute bekannten Termin. ETFs haben keinen.
- Kurslücken: Ein Stopp kann schlechter ausgeführt werden als sein Preis.
- Berechnet werden die letzten 1'500 Tagesbalken. Ein Symbol braucht 200 Tagesbalken bis zur ersten Prognose.
- Modell und Prüftabelle rechnen mit dividendenbereinigten Kursen, unabhängig von der Einstellung des Charts; die Linien liegen auf den Kursen des Charts.
- Die Daten von TradingView weichen von den Yahoo-Daten des Tests ab. Vergangene Abdeckung garantiert keine künftige.

Nur zur Information und Bildung. Keine Anlageberatung und keine Empfehlung, etwas zu kaufen oder zu verkaufen. Beim Handeln kann mehr verloren gehen als der Abstand zum Stopp. Für deine Entscheidungen und Positionsgrössen bist du selbst verantwortlich.
