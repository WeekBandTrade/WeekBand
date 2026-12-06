# WeekBand Risk Tool

## English (TradingView)

The text as published on TradingView, in TradingView's markup.

```text
WeekBand Risk Tool shows how far a price has usually moved over the next 5 trading days, and what that means for your stop and your position size. It is a risk tool. It does not tell you when to buy or sell, and it does not predict direction.

[b]What you see[/b]

[list]
[*]Normal range and wide range. Two bands around the last daily close for the coming 5 trading days. The normal range (±1σ) is sized so that the close 5 days later was inside it about 68 % of the time in the test below, the wide range (±2σ) about 95 %. The dashed lines are today's ranges, drawn 5 bars ahead.
[*]Bands on past bars. The solid bands are the ranges that were made 5 bars earlier, drawn on the bar where their 5 days end. You can compare every past close with the range that had been given for it. They are shifted on purpose and are not today's ranges.
[*]Position size. From your account, your risk in percent and the distance to your stop; with no stop typed, from the last close to the edge of the normal range. The size is set so that the loss at your stop is about the risk you set or less, before costs; a gap or slippage past the stop can make it larger. The Simple view rounds down to the smallest tradable size (whole shares for stocks).
[*]Band audit table. For the symbol on your chart and its last 250 daily bars: how often the close 5 bars later was inside each range, and how often a daily low reached the lower edge of the normal range. A poor number is shown like a good one. Nothing is hidden or coloured by how good it is.
[*]Swings compared with the symbol's own past. Today's forecast against the previous 756 daily forecasts of the same symbol, about 3 years: lower than normal (below the 25th percentile), normal, higher than normal (above the 75th), much higher than normal (above the 95th). Also shown as background colour.
[*]Earnings warning when a report is expected within the next 5 trading days.
[/list]

The Simple view (default) says all this in sentences, in English or German. The Standard view adds the numbers: forecast volatility, a stop at the lower edge of the normal range, and two targets at the upper edges with their risk-reward ratio. A watchlist of up to 20 symbols and three alerts (band touched, swings turn much higher than normal, earnings ahead) can be switched on in the settings.

The traffic light, a pre-trade risk check, is held back until it passes our internal test.

[b]How it works[/b]

A linear model turns 20 inputs from daily bars into a forecast of the volatility of the next 5 trading days. The inputs are: returns over 1, 5, 20 and 60 days, the 20- and 60-day volatility, RSI, volume against its 20-day average, the distance from the 50- and 200-day average, Parkinson and Garman-Klass range volatility over 5 and 20 days, the returns of SPY over 1, 5 and 20 days, and the level of the VIX with its 1- and 5-day change.

Half width of a band = k × forecast volatility × √(5/252), in log price, with k = 1.119 for the normal range and 2.570 for the wide range. Both k were measured on forecasts the model made for years it had not been fitted on (2014 to 2025, 300,079 forecasts).

The model was fitted once, on daily data of 100 large US stocks from 2011 to 2025 (371,812 rows). Its numbers are fixed in the script and are refitted once a year. After such an update the bands on past bars are recalculated with the new numbers. Bands on bars up to 2025 belong to years the model was fitted on and are drawn faint.

The source code is open: every statement here about how the script calculates can be checked in the code, and the audit table shows how the bands did on your own symbol.

[b]What was tested[/b]

[list]
[*]100 large US stocks, 2015 to 2026, 298,337 five-day windows. Each year was forecast by a model fitted on earlier years only. The close 5 days later was inside the normal range in 67.5 % of windows and inside the wide range in 94.8 %. By year the share for the normal range lay between 64.7 % (2018) and 72.8 % (2015).
[*]Symbols the model was never fitted on, same years: 49 other US stocks 68.4 % and 95.2 %; SPY, QQQ and IWM 67.7 % and 96.4 %; ten large crypto coins 70.1 % and 93.4 %.
[*]A stop on the edge of the normal range is not safe from ordinary movement. In 30.3 % of windows a daily low reached the lower edge within the 5 days, and in 33.1 % a daily high reached the upper edge (100 stocks, 2015 to 2025, 276,137 windows). These are measured frequencies of the past, not probabilities for your trade.
[*]One symbol scatters. Over 250 consecutive windows of a single stock, nine in ten readings lay between 58.4 % and 76.4 % for the normal range, between 90.4 % and 98.4 % for the wide range, and between 21.6 % and 40.0 % for the lower edge being reached. The audit table shows these ranges next to your symbol's numbers.
[*]Bands built from the plain 20-day volatility and calibrated the same way covered 67.9 % and 95.1 % in the same test. So the figures above show that the bands are sized about right on average. They do not show that this model beats a simpler one.
[/list]

The figures in this section were measured on Yahoo daily data, 2015–2026, adjusted for splits and dividends. The stocks were large when they were picked, so companies that shrank or were delisted are missing, which flatters the figures somewhat.

[b]What was tried and left out[/b]

[list]
[*]Stop probabilities. A table giving the chance that a stop is hit within 1, 5 or 20 days was built and tested on 2022 to 2026 against criteria fixed beforehand. It failed: at 5 days its figures for stocks were off by up to 4.4 percentage points where 3.0 were allowed, and for ETFs it failed at every horizon. It is not in the script, and the script shows no probability of a stop being hit.
[/list]

[b]How to use it[/b]

[list=1]
[*]Open a daily chart (1D) with candles, bars or a line. Supported: US-listed stocks and ETFs, and large crypto coins.
[*]In the settings, under Risk, enter your account size, its currency and the risk per position in percent. Choose Long or Short.
[*]Type your stop, and your planned entry if it differs from the last close.
[*]Read the size, and compare your stop with the normal range shown above it. Then look at the audit table to see how the bands did on this symbol.
[/list]

Set alerts to "Once Per Bar Close". If you also use the lite version of this script, add only one of the two to a chart: they show the same bands.

Language: the Simple view can be switched to German. Every German text is the translation of the English text you see with Language set to English, and the input names carry both languages ("Your stop / Dein Stopp").

[b]Limits[/b]

[list]
[*]Closed daily bars only. Nothing is calculated from the bar that is still trading, and no value changes after its bar has closed. When we checked, TradingView confirmed a daily bar some time after the close and before the next open, so a day's values can appear late. Until then the script shows the previous day's values with their date.
[*]Data requests: SPY and the chart's symbol are requested without lookahead. The VIX is requested with lookahead and an offset of at least one bar, which returns finished VIX days only, the same on past and live bars.
[*]Standard daily charts only. On other timeframes and on Heikin Ashi, Renko and similar charts it shows a note and calculates nothing.
[*]Markets. On forex, non-US stocks, futures, indices and anything else that was not tested, it shows "Not tested on this market" and still shows its numbers, without status colours: no background colour, and the warnings and the Standard view's targets in grey. Treat the numbers as untested. A symbol without volume gets no forecast. Crypto was tested on Yahoo daily data of ten large coins.
[*]Earnings are flagged, not modelled. The ranges know nothing about a report and a move on earnings can be much larger. The flag looks 8 calendar days ahead from the last closed bar: it can include a sixth session, and with two holidays in the window it can miss the fifth. ETFs have no date. The date is the one known today; past bars do not show what was known then.
[*]Gaps. A stop can be filled worse than its price, so the loss can be larger than the risk you set.
[*]The script calculates the last 1,500 daily bars. A higher "Calculated bars" setting adds nothing. A symbol needs 200 daily bars before the first forecast and 252 forecasts more before the comparison with its own past.
[*]Dividends. The model and the audit table use dividend-adjusted prices whatever your chart's setting is. The lines are drawn on the prices your chart shows. On an unadjusted chart a candle can cross a band on an ex-dividend day without the table counting it.
[*]The watchlist reads SPY and VIX on the chart's calendar and is right for US stocks only.
[*]In a week with a market holiday the "until" date of the ranges is one trading day early.
[*]TradingView's data differ from the Yahoo data of the test, so the values on your chart can differ from the tested ones. Past coverage does not guarantee future coverage.
[/list]

[b]Why it is different[/b]

Volatility bands are common. This one states what its bands were sized to and how they did out of sample, and it keeps checking them on your own chart with the audit table, poor numbers included. The position size ties the bands to the two things a beginner controls before a trade: where the stop is and how large the position is.

For information and education only. This is not investment advice and not a recommendation to buy or sell anything. The script measures past price ranges. Trading can lose more than the stop distance. You are responsible for your own decisions and position sizes.
```

## Deutsch

**WeekBand Risk Tool** zeigt, wie weit sich ein Kurs in den nächsten 5 Handelstagen üblicherweise bewegt hat und was das für deinen Stopp und deine Positionsgrösse heisst. Es ist ein Risikowerkzeug. Es sagt nicht, wann du kaufen oder verkaufen sollst, und es sagt keine Richtung voraus.

### Was du siehst

- **Normale und grosse Bewegung.** Zwei Bänder um den letzten Tagesschlusskurs für die kommenden 5 Handelstage. Die normale Bewegung (±1σ) ist so bemessen, dass der Schlusskurs 5 Tage später im Test unten in etwa 68 % der Fälle darin lag, die grosse Bewegung (±2σ) in etwa 95 %. Die gestrichelten Linien sind die heutigen Bereiche, 5 Balken nach vorn gezeichnet.
- **Bänder auf vergangenen Balken.** Die durchgezogenen Bänder sind die Bereiche, die 5 Balken vorher berechnet wurden, gezeichnet auf dem Balken, an dem ihre 5 Tage enden. So lässt sich jeder vergangene Schlusskurs mit dem Bereich vergleichen, der für ihn galt. Sie sind absichtlich verschoben und nicht die heutigen Bereiche.
- **Positionsgrösse.** Aus Konto, Risiko in Prozent und Abstand zu deinem Stopp; ohne eingegebenen Stopp vom letzten Schlusskurs zum Rand der normalen Bewegung. Die Grösse ist so gewählt, dass der Verlust an deinem Stopp etwa dem eingestellten Risiko entspricht oder kleiner ist, vor Kosten; eine Kurslücke oder Slippage über den Stopp hinaus kann ihn grösser machen. Die einfache Ansicht rundet auf die kleinste handelbare Menge ab (bei Aktien ganze Stücke).
- **Band-Prüftabelle.** Für das Symbol im Chart und seine letzten 250 Tagesbalken: wie oft der Schlusskurs 5 Balken später im jeweiligen Bereich lag und wie oft ein Tagestief die untere Grenze der normalen Bewegung erreichte. Eine schlechte Zahl steht da wie eine gute. Nichts wird ausgeblendet oder nach Güte eingefärbt.
- **Schwankung im Vergleich zur eigenen Vergangenheit.** Die heutige Prognose gegenüber den 756 vorherigen Tagesprognosen desselben Symbols, rund 3 Jahre: tiefer als normal (unter dem 25. Perzentil), normal, höher als normal (über dem 75.), viel höher als normal (über dem 95.). Auch als Hintergrundfarbe.
- **Warnung vor Quartalszahlen**, wenn in den nächsten 5 Handelstagen ein Bericht erwartet wird.

Die einfache Ansicht (Voreinstellung) sagt das in Sätzen, auf Deutsch oder Englisch. Die Standardansicht ergänzt die Zahlen: prognostizierte Volatilität, einen Stopp an der unteren Grenze der normalen Bewegung, und zwei Ziele an den oberen Grenzen mit Chance-Risiko-Verhältnis. Eine Watchlist mit bis zu 20 Symbolen und drei Alarme (Band berührt, Schwankung wird viel höher als normal, Quartalszahlen stehen an) lassen sich in den Einstellungen einschalten.

Die Ampel, ein Risiko-Check vor dem Trade, ist zurückgestellt, bis sie unseren internen Test besteht.

### Wie es rechnet

Ein lineares Modell macht aus 20 Eingaben aus Tagesbalken eine Prognose der Volatilität der nächsten 5 Handelstage. Die Eingaben: Renditen über 1, 5, 20 und 60 Tage, die Volatilität über 20 und 60 Tage, RSI, das Volumen im Verhältnis zu seinem 20-Tage-Schnitt, der Abstand zum 50- und 200-Tage-Schnitt, die Spannen-Volatilität nach Parkinson und Garman-Klass über 5 und 20 Tage, die Renditen des SPY über 1, 5 und 20 Tage sowie der Stand des VIX mit seiner Veränderung über 1 und 5 Tage.

Halbe Bandbreite = k × prognostizierte Volatilität × √(5/252), im logarithmierten Kurs, mit k = 1,119 für die normale und 2,570 für die grosse Bewegung. Beide k wurden an Prognosen gemessen, die das Modell für Jahre abgab, auf denen es nicht angepasst war (2014 bis 2025, 300'079 Prognosen).

Das Modell wurde einmal angepasst, mit Tagesdaten von 100 grossen US-Aktien von 2011 bis 2025 (371'812 Zeilen). Seine Zahlen stehen fest im Skript und werden einmal im Jahr neu angepasst. Nach einem solchen Update werden die Bänder auf vergangenen Balken mit den neuen Zahlen neu berechnet. Bänder auf Balken bis 2025 gehören zu Jahren, mit denen das Modell angepasst wurde, und sind blasser gezeichnet.

Der Quellcode ist offen: Jede Aussage hier darüber, wie das Skript rechnet, lässt sich im Code nachprüfen, und die Prüftabelle zeigt, wie die Bänder bei deinem Symbol abgeschnitten haben.

### Was getestet wurde

- 100 grosse US-Aktien, 2015 bis 2026, 298'337 Fünf-Tage-Fenster. Jedes Jahr wurde von einem Modell prognostiziert, das nur mit früheren Jahren angepasst war. Der Schlusskurs 5 Tage später lag in 67,5 % der Fenster in der normalen und in 94,8 % in der grossen Bewegung. Je nach Jahr lag der Anteil für die normale Bewegung zwischen 64,7 % (2018) und 72,8 % (2015).
- Symbole, mit denen das Modell nie angepasst wurde, gleiche Jahre: 49 weitere US-Aktien 68,4 % und 95,2 %; SPY, QQQ und IWM 67,7 % und 96,4 %; zehn grosse Kryptowährungen 70,1 % und 93,4 %.
- Ein Stopp an der Grenze der normalen Bewegung ist vor gewöhnlichen Schwankungen nicht sicher. In 30,3 % der Fenster erreichte ein Tagestief innerhalb der 5 Tage die untere Grenze, in 33,1 % ein Tageshoch die obere (100 Aktien, 2015 bis 2025, 276'137 Fenster). Das sind gemessene Häufigkeiten der Vergangenheit, keine Wahrscheinlichkeiten für deinen Trade.
- Ein einzelnes Symbol streut. Über 250 aufeinanderfolgende Fenster einer einzelnen Aktie lagen neun von zehn Messungen zwischen 58,4 % und 76,4 % für die normale Bewegung, zwischen 90,4 % und 98,4 % für die grosse und zwischen 21,6 % und 40,0 % für das Erreichen der unteren Grenze. Die Prüftabelle zeigt diese Bereiche neben den Zahlen deines Symbols.
- Bänder aus der gewöhnlichen 20-Tage-Volatilität, gleich kalibriert, deckten im selben Test 67,9 % und 95,1 % ab. Die Zahlen oben zeigen also, dass die Bänder im Schnitt etwa richtig bemessen sind. Sie zeigen nicht, dass dieses Modell ein einfacheres schlägt.

Die Zahlen in diesem Abschnitt wurden mit Yahoo-Tagesdaten gemessen, 2015–2026, bereinigt um Splits und Dividenden. Die Aktien waren bei der Auswahl gross; Firmen, die geschrumpft sind oder dekotiert wurden, fehlen, was die Zahlen etwas schönt.

### Was versucht und weggelassen wurde

- **Stopp-Wahrscheinlichkeiten.** Eine Tabelle, die angibt, mit welcher Wahrscheinlichkeit ein Stopp innert 1, 5 oder 20 Tagen erreicht wird, wurde gebaut und an 2022 bis 2026 getestet, mit vorher festgelegten Kriterien. Sie ist durchgefallen: Bei 5 Tagen lagen ihre Werte für Aktien um bis zu 4,4 Prozentpunkte daneben, erlaubt waren 3,0, und für ETFs fiel sie bei jedem Horizont durch. Sie ist nicht im Skript, und das Skript zeigt keine Wahrscheinlichkeit, dass ein Stopp erreicht wird.

### So benutzt du es

1. Tageschart (1D) mit Kerzen, Balken oder Linie öffnen. Unterstützt: in den USA kotierte Aktien und ETFs sowie grosse Kryptowährungen.
2. In den Einstellungen unter «Risk / Risiko» Kontogrösse, Kontowährung und Risiko pro Position in Prozent eingeben, Long oder Short wählen.
3. Deinen Stopp eingeben, und den geplanten Einstieg, falls er vom letzten Schlusskurs abweicht.
4. Die Grösse lesen und deinen Stopp mit der normalen Bewegung darüber vergleichen. Dann in der Prüftabelle nachsehen, wie die Bänder bei diesem Symbol abgeschnitten haben.

Alarme auf «Einmal pro Balkenschluss» stellen. Wer auch die Lite-Version nutzt, legt nur eines der beiden Skripte auf einen Chart: Sie zeigen dieselben Bänder.

### Grenzen

- Nur abgeschlossene Tagesbalken. Aus dem laufenden Balken wird nichts berechnet, und kein Wert ändert sich, nachdem sein Balken geschlossen hat. Bei unserer Prüfung bestätigte TradingView einen Tagesbalken erst einige Zeit nach Börsenschluss und vor der nächsten Eröffnung; die Werte eines Tages können deshalb verspätet erscheinen. Bis dahin zeigt das Skript die Werte des Vortags mit Datum.
- Nur gewöhnliche Tagescharts. In anderen Zeiteinheiten und auf Heikin Ashi, Renko und ähnlichen Charts zeigt es einen Hinweis und rechnet nichts.
- Märkte. Bei Forex, Nicht-US-Aktien, Futures, Indizes und allem anderen Ungetesteten zeigt es «Auf diesem Markt nicht getestet» und trotzdem seine Zahlen, aber ohne Statusfarben: keine Hintergrundfarbe, und die Warnungen und die Ziele der Standardansicht in Grau. Behandle die Zahlen als ungetestet. Ein Symbol ohne Volumen bekommt keine Prognose. Krypto wurde mit Yahoo-Tagesdaten von zehn grossen Coins getestet.
- Quartalszahlen werden markiert, nicht eingerechnet. Die Bereiche wissen nichts von einem Bericht, und die Bewegung kann dann viel grösser sein. Die Markierung schaut ab dem letzten abgeschlossenen Balken 8 Kalendertage voraus: Sie kann einen sechsten Handelstag erfassen und bei zwei Feiertagen im Fenster den fünften verpassen. ETFs haben keinen Termin. Der Termin ist der heute bekannte; vergangene Balken zeigen nicht, was damals bekannt war.
- Kurslücken. Ein Stopp kann schlechter ausgeführt werden als sein Preis, der Verlust also grösser sein als das eingestellte Risiko.
- Das Skript berechnet die letzten 1'500 Tagesbalken. Ein höherer Wert bei «Calculated bars» bringt nichts. Ein Symbol braucht 200 Tagesbalken bis zur ersten Prognose und 252 weitere Prognosen bis zum Vergleich mit der eigenen Vergangenheit.
- Dividenden. Modell und Prüftabelle rechnen mit dividendenbereinigten Kursen, unabhängig von der Einstellung des Charts. Die Linien liegen auf den Kursen, die dein Chart zeigt. In einem unbereinigten Chart kann eine Kerze an einem Ex-Dividenden-Tag ein Band kreuzen, ohne dass die Tabelle es zählt.
- Die Watchlist liest SPY und VIX im Kalender des Charts und stimmt nur für US-Aktien.
- In einer Woche mit Börsenfeiertag liegt das «bis»-Datum der Bereiche einen Handelstag zu früh.
- Die Daten von TradingView weichen von den Yahoo-Daten des Tests ab; die Werte in deinem Chart können deshalb von den getesteten abweichen. Vergangene Abdeckung garantiert keine künftige.

Nur zur Information und Bildung. Keine Anlageberatung und keine Empfehlung, etwas zu kaufen oder zu verkaufen. Das Skript misst vergangene Kursspannen. Beim Handeln kann mehr verloren gehen als der Abstand zum Stopp. Für deine Entscheidungen und Positionsgrössen bist du selbst verantwortlich.
