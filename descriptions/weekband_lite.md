# WeekBand Lite

**Lite still uses the previous method** (a linear model with two fixed factors), not the method of the current script, and the
current forward record does not cover it. / **Lite nutzt weiterhin die vorherige Methode** (ein lineares Modell mit zwei
festen Faktoren), nicht die des aktuellen Skripts, und die aktuelle Forward-Bilanz gilt nicht für Lite.

## English (TradingView)

The text in TradingView's markup. WeekBand Lite is not published on TradingView.

```text
WeekBand Lite draws a range for the coming 5 trading days around the last daily close. It has few elements on the chart and uses an earlier method than the larger risk tool, so the two show different ranges. It does not tell you when to buy or sell, and it does not predict direction.

[b]What you see[/b]

[list]
[*]Typical range and wide range. Two bands for the coming 5 trading days. The typical range (±1σ) aims to hold about 68 % of the closes 5 days later, the wide range (±2σ) about 95 %. These are targets, not results. The dashed lines are today's ranges, drawn 5 bars ahead. The ranges are about that closing price, not about the way there: within the 5 days the price reaches an edge more often than it closes outside it. A label under them gives the date of the close the forecast belongs to, and says so when it is out of date.
[*]Bands on past bars. The solid bands are the ranges that were made 5 bars earlier, drawn on the bar where their 5 days end, so every past close can be compared with the range given for it. They are shifted on purpose.
[*]Band audit table. For the symbol on your chart and its last 250 daily bars: how often the close 5 bars later was inside each range, and how often a daily low reached the lower edge of the typical range. Poor numbers are shown like good ones.
[*]Swings compared with the symbol's own last 3 years (lower than normal, normal, higher, much higher), also as background colour outside the plain Simple view, and a note when earnings fall inside the 5-day window ("The range may be too narrow"); a stock without a known date says so in grey.
[/list]

The Simple view (default) keeps the chart light: the typical range only, a short audit table (the two measured shares and, in grey, how many of the 250 days come from years the model learned from: on those days it is checked against prices it already knew, and the line goes away once all 250 days are newer), no background colour. "Simple + full chart" and the Standard view show everything. The small table sits at the top right; "Table position" in the settings moves it.

[b]What the full version has and this one does not[/b]

A position size for your own stop, a line for that stop, a table with all numbers, a watchlist and alerts. The larger script also computes its ranges with a newer method.

The traffic light, a pre-trade risk check, is held back until it passes our internal test.

[b]How it works[/b]

A linear model turns 20 inputs from daily bars (returns, volatility over several windows, RSI, volume, distance from moving averages, range volatility, SPY returns, VIX level and change) into a forecast of the volatility of the next 5 trading days. Half width of a band = k × forecast volatility × √(5/252), in log price, with k = 1.119 for the typical range and 2.570 for the wide range, both measured on forecasts for years the model had not been fitted on (2014 to 2025). The model was fitted on daily data of 100 large US stocks from 2011 to 2025. Its numbers are fixed in the script and refitted once a year; after an update the bands on past bars are recalculated. Bands on bars up to 2025 are drawn faint because the model was fitted on those years.

The source code is open: every statement here about how the script calculates can be checked in the code, and the audit table shows how the bands did on your own symbol.

[b]What was tested[/b]

[list]
[*]The earlier method was tested on daily bars of US stocks and of SPY, QQQ and IWM. In a later test on ten of the largest US stocks and ETFs its typical range held fewer closes than its target. That is why the larger script changed its method.
[*]A stop on the edge of the typical range is not safe from ordinary movement.
[*]One symbol scatters. Over 250 windows of a single stock the measured shares can lie far from the targets. The audit table shows them for your symbol.
[*]In our tests these ranges were no better than ranges from plain 20-day volatility.
[/list]

[b]Left out after testing[/b]

A table of stop-hit probabilities was tested against criteria fixed beforehand and failed. It is not in the script, and the script shows no probability of a stop being hit.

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
[*]Tested are daily charts of US-listed stocks and of SPY, QQQ and IWM. On everything else (other ETFs, crypto, forex, non-US stocks, futures, indices) the model still calculates wherever it has its inputs, and the script shows "Not tested on this symbol" with its numbers, without status colours: no background colour, and its warnings in grey. Treat them as untested. Crypto gets a note of its own: it trades every day, so 5 daily bars are not a trading week. No volume, no forecast.
[*]Earnings are flagged, not modelled: a move on a report can be much larger than the ranges. The flag looks to the day after the fifth trading day and uses the date known today. ETFs have no date.
[*]Gaps: a stop can be filled worse than its price.
[*]The last 1,500 daily bars are calculated. A symbol needs 200 daily bars before the first forecast.
[*]Model and audit table use dividend-adjusted prices whatever the chart's setting; the lines are drawn on the chart's prices.
[*]TradingView's data differ from those of the test. Past coverage does not guarantee future coverage.
[/list]

For information and education only. Not investment advice and not a recommendation to buy or sell anything. Trading can lose more than the stop distance. You are responsible for your own decisions and position sizes.
```

## Deutsch

**WeekBand Lite** zeichnet um den letzten Tagesschlusskurs einen Bereich für die kommenden 5 Handelstage. Es hat wenige Elemente im Chart und rechnet mit einer früheren Methode als das grössere Skript; die beiden zeigen deshalb verschiedene Bereiche. Es sagt nicht, wann du kaufen oder verkaufen sollst, und es sagt keine Richtung voraus.

### Was du siehst

- **Üblicher und weiter Bereich.** Zwei Bänder für die kommenden 5 Handelstage. Der übliche Bereich (±1σ) soll etwa 68 % der Schlusskurse 5 Tage später halten, der weite (±2σ) etwa 95 %. Das sind Ziele, keine Ergebnisse. Gestrichelt: die heutigen Bereiche, 5 Balken nach vorn. Die Bereiche gelten für diesen Schlusskurs, nicht für den Weg dorthin: Innerhalb der 5 Tage erreicht der Kurs eine Grenze öfter, als er ausserhalb schliesst. Ein Etikett darunter nennt das Datum des Schlusskurses, zu dem die Prognose gehört, und sagt es, wenn sie veraltet ist.
- **Bänder auf vergangenen Balken.** Die durchgezogenen Bänder wurden 5 Balken vorher berechnet und stehen auf dem Balken, an dem ihre 5 Tage enden. Sie sind absichtlich verschoben.
- **Band-Prüftabelle.** Für das Symbol im Chart und seine letzten 250 Tagesbalken: wie oft der Schlusskurs 5 Balken später im Bereich lag und wie oft ein Tagestief die untere Grenze erreichte. Schlechte Zahlen stehen da wie gute.
- **Schwankung im 3-Jahres-Vergleich** des Symbols, auch als Hintergrundfarbe (ausser in der schlichten einfachen Ansicht), und ein Hinweis, wenn Quartalszahlen in das 5-Tage-Fenster fallen («Der Bereich kann zu eng sein»); bei einer Aktie ohne bekannten Termin steht das in Grau da.

Die einfache Ansicht (Voreinstellung) hält den Chart leicht: nur der übliche Bereich, eine kurze Prüftabelle (die zwei gemessenen Anteile und, in Grau, wie viele der 250 Tage aus Jahren stammen, aus denen das Modell gelernt hat: An diesen Tagen wird es an Kursen geprüft, die es schon kannte, und die Zeile verschwindet, sobald alle 250 Tage neuer sind), keine Hintergrundfarbe. «Simple + full chart» und die Standardansicht zeigen alles. Die kleine Tabelle steht oben rechts; «Table position» in den Einstellungen verschiebt sie.

### Was das Risk Tool mehr hat

Eine Positionsgrösse für deinen eigenen Stopp, eine Linie für diesen Stopp, eine Tabelle mit allen Zahlen, eine Watchlist und Alarme. Ausserdem rechnet das grössere Skript seine Bereiche mit einer neueren Methode.

Die Ampel, ein Risiko-Check vor dem Trade, ist zurückgestellt, bis sie unseren internen Test besteht.

### Wie es rechnet

Ein lineares Modell macht aus 20 Eingaben aus Tagesbalken (Renditen, Volatilität über mehrere Zeiträume, RSI, Volumen, Abstand zu gleitenden Durchschnitten, Spannen-Volatilität, SPY-Renditen, VIX-Stand und -Veränderung) eine Prognose der Volatilität der nächsten 5 Handelstage. Halbe Bandbreite = k × prognostizierte Volatilität × √(5/252), im logarithmierten Kurs, mit k = 1,119 und 2,570, beide gemessen an Prognosen für Jahre, auf denen das Modell nicht angepasst war (2014 bis 2025). Angepasst wurde es mit Tagesdaten von 100 grossen US-Aktien von 2011 bis 2025. Die Zahlen stehen fest im Skript und werden einmal im Jahr neu angepasst; danach werden die Bänder auf vergangenen Balken neu berechnet. Bänder auf Balken bis 2025 sind blasser, weil das Modell mit diesen Jahren angepasst wurde.

Der Quellcode ist offen: Jede Aussage hier darüber, wie das Skript rechnet, lässt sich im Code nachprüfen, und die Prüftabelle zeigt, wie die Bänder bei deinem Symbol abgeschnitten haben.

### Was getestet wurde

- Getestet wurde die frühere Methode auf Tagesbalken von US-Aktien sowie von SPY, QQQ und IWM. In einem späteren Test auf zehn der grössten US-Aktien und ETFs hielt ihr üblicher Bereich weniger Schlusskurse als angestrebt. Darum hat das grössere Skript die Methode gewechselt.
- Ein Stopp an der Grenze des üblichen Bereichs ist vor gewöhnlichen Schwankungen nicht sicher.
- Ein einzelnes Symbol streut. Über 250 Fenster einer einzelnen Aktie können die gemessenen Anteile weit von den Zielen entfernt liegen. Die Prüftabelle zeigt sie für dein Symbol.
- In unseren Tests waren diese Bereiche nicht besser als Bereiche aus der einfachen 20-Tage-Volatilität.

### Nach dem Test weggelassen

Eine Tabelle mit Stopp-Wahrscheinlichkeiten wurde mit vorher festgelegten Kriterien getestet und ist durchgefallen. Sie ist nicht im Skript, und das Skript zeigt keine Wahrscheinlichkeit, dass ein Stopp erreicht wird.

### Grenzen

- Nur abgeschlossene Tagesbalken. Aus dem laufenden Balken wird nichts berechnet, und kein Wert ändert sich, nachdem sein Balken geschlossen hat. Bei unserer Prüfung bestätigte TradingView einen Tagesbalken erst einige Zeit nach Börsenschluss; die Werte eines Tages können deshalb verspätet erscheinen.
- Nur gewöhnliche Tagescharts; sonst zeigt es einen Hinweis und rechnet nichts.
- Getestet sind Tagescharts von in den USA kotierten Aktien sowie von SPY, QQQ und IWM. Bei allem anderen (andere ETFs, Krypto, Forex, Nicht-US-Aktien, Futures, Indizes) rechnet das Modell weiter, wo es seine Eingaben hat, und das Skript zeigt «Auf diesem Symbol nicht getestet» und seine Zahlen, aber ohne Statusfarben: keine Hintergrundfarbe, und seine Warnungen in Grau. Behandle sie als ungetestet. Krypto bekommt einen eigenen Hinweis: Es wird jeden Tag gehandelt, 5 Tagesbalken sind also keine Handelswoche. Ohne Volumen keine Prognose.
- Quartalszahlen werden markiert, nicht eingerechnet: Die Bewegung kann dann viel grösser sein als die Bereiche. Die Markierung schaut bis zum Tag nach dem fünften Handelstag und nutzt den heute bekannten Termin. ETFs haben keinen.
- Kurslücken: Ein Stopp kann schlechter ausgeführt werden als sein Preis.
- Berechnet werden die letzten 1'500 Tagesbalken. Ein Symbol braucht 200 Tagesbalken bis zur ersten Prognose.
- Modell und Prüftabelle rechnen mit dividendenbereinigten Kursen, unabhängig von der Einstellung des Charts; die Linien liegen auf den Kursen des Charts.
- Die Daten von TradingView weichen von denen des Tests ab. Vergangene Abdeckung garantiert keine künftige.

Nur zur Information und Bildung. Keine Anlageberatung und keine Empfehlung, etwas zu kaufen oder zu verkaufen. Beim Handeln kann mehr verloren gehen als der Abstand zum Stopp. Für deine Entscheidungen und Positionsgrössen bist du selbst verantwortlich.
