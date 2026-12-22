# WeekBand Lite

## English (TradingView)

The text in TradingView's markup. WeekBand Lite is not published on TradingView.

```text
WeekBand Lite draws a range for the coming 5 trading days around the last daily close. It shows the same ranges as the larger risk tool with fewer elements on the chart. It does not tell you when to buy or sell, and it does not predict direction.

[b]What you see[/b]

[list]
[*]Typical range and wide range. Two bands for the coming 5 trading days. The typical range (±1σ) aims to hold about 68 % of the closes 5 days later, the wide range (±2σ) about 95 %. These are targets, not results. The dashed lines are today's ranges, drawn 5 bars ahead. The ranges are about that closing price, not about the way there: within the 5 days the price reaches an edge more often than it closes outside it. A label under them gives the date of the close the forecast belongs to, and says so when it is out of date.
[*]Bands on past bars. The solid bands are the ranges that were made 5 bars earlier, drawn on the bar where their 5 days end, so every past close can be compared with the range given for it. They are shifted on purpose.
[*]Band audit table. For the symbol on your chart and its last 250 daily bars: how often the close 5 bars later was inside each range, and how often a daily low reached the lower edge of the typical range. Poor numbers are shown like good ones.
[*]Swings compared with the symbol's own last 3 years (lower than normal, normal, higher, much higher), also as background colour outside the plain Simple view, and a note when earnings fall inside the 5-day window ("The range may be too narrow"); a stock without a known date says so in grey.
[/list]

The Simple view (default) keeps the chart light: the typical range only, a short audit table with two measured shares, no background colour. "Simple + full chart" and the Standard view show everything. The small table sits at the top right; "Table position" in the settings moves it.

[b]What WeekBand Risk Tool has and this one does not[/b]

A position size for your own stop, a line for that stop, a table with all numbers, a watchlist and alerts.

The traffic light, a pre-trade risk check, did not pass its test and is switched off.

[b]How it works[/b]

1. Forecast. Each day's variance is the squared overnight move plus the Garman-Klass estimate from that day's open, high, low and close. A regression on the last day, the last 5 and the last 22 days forecasts the volatility of the next 5 trading days. The coefficients are the published ones of Andersen, Bollerslev and Diebold (2007), "Roughing It Up", Review of Economics and Statistics 89(4), Table 2B, estimated there on S&P 500 futures.

2. Scale. The script takes the last 500 five-day windows of your chart that have ended and divides each move by the forecast made for it. Sorted by size, the multiple at the 68.27 % point of these 500 becomes the typical range, the one at the 95.45 % point the wide range. Both are applied to today's forecast.

So the ranges follow your chart's own history. The multiples never come from other symbols, and nothing has to be refitted. Both multiples are recalculated on every closed bar and use only windows that had ended by then.

The source code is open: every statement here about how the script calculates can be checked in the code, and the audit table shows how the bands did on your own symbol.

[b]What was tested[/b]

[list]
[*]Symbols: past daily bars of SPY, QQQ, IWM, DIA and the large US stocks on the script's list (TESTED in the source code). The first ten (SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, META and TSLA) were tested together, the other stocks later, one by one, in a test on 20 December 2026 over many years of past prices. The list applies to the US listings only. Every other symbol, including one of these companies on an exchange outside the US, shows its numbers with a note that it is not on the list.
[*]Question: does the close 5 trading days later fall inside the ranges about as often as they aim at? The rules for a pass were written down before each test. The method passed them on the first ten symbols as a group. The other stocks were judged one by one: each of them is on the list only if, in both test periods (2011 to July 2022 and July 2022 to December 2026), the close landed inside both ranges about as often as targeted, within a tolerance fixed before the test. Some stocks did not meet it and are not on the list. The note on a chart can therefore mean two things: the symbol was never tested, or it was tested and did not make the list. The tests ran outside TradingView on another data source, so this text gives no percentages from them. Look at the audit table on your own chart instead.
[*]Known weak spot: the typical range tends to be too narrow in calm markets and too wide in volatile ones.
[*]Judged together as a group, 14 of the stocks on the list did not pass every check that the first ten symbols passed: GOOGL, AVGO, LLY, BRK.B, WMT, JPM, MU, V, AMD, XOM, JNJ, MA, ABBV and COST. They are on the list because each of them met the rule above on its own. In the first period their typical range was too narrow in calm markets and too wide in volatile ones. In the second, too many of the closes outside the wide range were above it and not below.
[*]The tests were not blind. The test years had been looked at in earlier studies, and the formula was chosen in one of them, on prices of every symbol on the list except DIA.
[*]The tests do not show that this method beats a simpler one. In the first test, the only one of the two that compared methods, other standard volatility methods, scaled on the chart's own history in the same way, did about as well.
[*]A stop on the edge of the typical range is not safe from ordinary movement: the range is sized for the close on the fifth day, not for the days before it.
[*]One symbol scatters. Over 250 windows of a single symbol the measured shares can lie far from the targets. A place on the list therefore says little about a single stock: the tolerance is wide, smaller errors go unnoticed, and the forecast there need not be good. The first ten are on the list for their group result only; by the rule for the other stocks, not all of them would be.
[/list]

The tested companies are large today; companies that shrank or were delisted are missing.

[b]Left out after testing[/b]

A table of stop-hit probabilities was tested against criteria fixed beforehand and failed. It is not in the script, and the script shows no probability of a stop being hit.

[b]How to use it[/b]

[list=1]
[*]Open a daily chart (1D) with candles, bars or a line.
[*]Read the typical range and its end date in the small table at the top right.
[*]Then read the audit table to see how the bands did on this symbol.
[/list]

Language: the Simple view can be switched to German. Every German text is the translation of the English text shown with Language set to English; the input names carry both languages.

[b]Limits[/b]

[list]
[*]Closed daily bars only. Nothing is calculated from the bar still trading and no range changes after its bar has closed. When we checked, TradingView confirmed a daily bar some time after the close and before the next open, so a day's values can appear late.
[*]Data requests: the chart's symbol and SPY (only as the US trading calendar) are requested without lookahead.
[*]Standard daily charts only; elsewhere it shows a note and calculates nothing.
[*]Markets. The script's list names the symbols on which the method passed a test on past daily prices, see above. On everything else the method still calculates, and the script shows "This symbol is not on the list of tested symbols" with its numbers, without status colours: no background colour, and the warnings in grey. Crypto gets a note of its own: it trades every day, so 5 daily bars are not a trading week.
[*]Earnings are flagged, not modelled: a move on a report can be much larger than the ranges. The flag looks to the day after the fifth trading day and uses the date known today. ETFs have no date.
[*]Gaps: a stop can be filled worse than its price.
[*]The last 1,500 daily bars are calculated. A symbol needs 527 daily bars before the first range; until then the script says "Calibrating".
[*]Forecast, multiples and audit table use dividend-adjusted prices whatever the chart's setting; the lines are drawn on the chart's prices.
[*]TradingView's data differ from those of the tests. Past coverage does not guarantee future coverage.
[/list]

For information and education only. Not investment advice and not a recommendation to buy or sell anything. Trading can lose more than the stop distance. You are responsible for your own decisions and position sizes.
```

## Deutsch

**WeekBand Lite** zeichnet um den letzten Tagesschlusskurs einen Bereich für die kommenden 5 Handelstage. Es zeigt dieselben Bereiche wie das grössere Skript, mit weniger Elementen im Chart. Es sagt nicht, wann du kaufen oder verkaufen sollst, und es sagt keine Richtung voraus.

### Was du siehst

- **Üblicher und weiter Bereich.** Zwei Bänder für die kommenden 5 Handelstage. Der übliche Bereich (±1σ) soll etwa 68 % der Schlusskurse 5 Tage später halten, der weite (±2σ) etwa 95 %. Das sind Ziele, keine Ergebnisse. Gestrichelt: die heutigen Bereiche, 5 Balken nach vorn. Die Bereiche gelten für diesen Schlusskurs, nicht für den Weg dorthin: Innerhalb der 5 Tage erreicht der Kurs eine Grenze öfter, als er ausserhalb schliesst. Ein Etikett darunter nennt das Datum des Schlusskurses, zu dem die Prognose gehört, und sagt es, wenn sie veraltet ist.
- **Bänder auf vergangenen Balken.** Die durchgezogenen Bänder wurden 5 Balken vorher berechnet und stehen auf dem Balken, an dem ihre 5 Tage enden. Sie sind absichtlich verschoben.
- **Band-Prüftabelle.** Für das Symbol im Chart und seine letzten 250 Tagesbalken: wie oft der Schlusskurs 5 Balken später im Bereich lag und wie oft ein Tagestief die untere Grenze erreichte. Schlechte Zahlen stehen da wie gute.
- **Schwankung im 3-Jahres-Vergleich** des Symbols, auch als Hintergrundfarbe (ausser in der schlichten einfachen Ansicht), und ein Hinweis, wenn Quartalszahlen in das 5-Tage-Fenster fallen («Der Bereich kann zu eng sein»); bei einer Aktie ohne bekannten Termin steht das in Grau da.

Die einfache Ansicht (Voreinstellung) hält den Chart leicht: nur der übliche Bereich, eine kurze Prüftabelle mit zwei gemessenen Anteilen, keine Hintergrundfarbe. «Simple + full chart» und die Standardansicht zeigen alles. Die kleine Tabelle steht oben rechts; «Table position» in den Einstellungen verschiebt sie.

### Was das Risk Tool mehr hat

Eine Positionsgrösse für deinen eigenen Stopp, eine Linie für diesen Stopp, eine Tabelle mit allen Zahlen, eine Watchlist und Alarme.

Die Ampel, ein Risiko-Check vor dem Trade, hat ihren Test nicht bestanden und ist ausgeschaltet.

### Wie es rechnet

1. **Prognose.** Die Varianz eines Tages ist die quadrierte Bewegung über Nacht plus die Garman-Klass-Schätzung aus Eröffnung, Hoch, Tief und Schluss. Eine Regression auf den letzten Tag, die letzten 5 und die letzten 22 Tage prognostiziert die Volatilität der nächsten 5 Handelstage. Die Koeffizienten sind die veröffentlichten von Andersen, Bollerslev und Diebold (2007), «Roughing It Up», Review of Economics and Statistics 89(4), Tabelle 2B, dort an S&P-500-Futures geschätzt.
2. **Skalierung.** Das Skript nimmt die letzten 500 abgeschlossenen Fünf-Tage-Fenster deines Charts und teilt jede Bewegung durch die Prognose, die für sie galt. Der Grösse nach geordnet, ergibt das Vielfache am 68,27-%-Punkt dieser 500 den üblichen Bereich, das am 95,45-%-Punkt den weiten. Beide werden auf die heutige Prognose angewendet.

Die Bereiche folgen also der eigenen Geschichte deines Charts. Die Vielfachen stammen nie von anderen Symbolen, und nichts muss neu angepasst werden. Beide Vielfachen werden auf jedem abgeschlossenen Balken neu berechnet und nutzen nur Fenster, die bis dahin zu Ende waren.

Der Quellcode ist offen: Jede Aussage hier darüber, wie das Skript rechnet, lässt sich im Code nachprüfen, und die Prüftabelle zeigt, wie die Bänder bei deinem Symbol abgeschnitten haben.

### Was getestet wurde

- Symbole: vergangene Tagesbalken von SPY, QQQ, IWM, DIA und den grossen US-Aktien auf der Liste des Skripts (im Quellcode unter TESTED). Die ersten zehn (SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, META und TSLA) wurden zusammen getestet, die anderen Aktien später einzeln, in einem Test vom 20. Dezember 2026 über viele Jahre vergangener Kurse. Die Liste gilt nur für die Kotierung in den USA. Jedes andere Symbol, auch eine dieser Firmen an einer Börse ausserhalb der USA, zeigt seine Zahlen mit dem Hinweis, dass es nicht auf der Liste steht.
- Frage: Liegt der Schlusskurs 5 Handelstage später etwa so oft in den Bereichen, wie sie es anstreben? Wann ein Test als bestanden gilt, stand jeweils vorher fest. Auf den ersten zehn Symbolen als Gruppe hat die Methode ihn bestanden. Die anderen Aktien wurden einzeln beurteilt: Jede von ihnen steht nur auf der Liste, wenn der Schlusskurs in beiden Testzeiträumen (2011 bis Juli 2022 und Juli 2022 bis Dezember 2026) etwa so oft in den beiden Bereichen lag, wie sie es anstreben, innerhalb einer vorher festgelegten Toleranz. Einige haben das nicht geschafft und fehlen deshalb auf der Liste. Der Hinweis im Chart kann also zweierlei heissen: Das Symbol wurde nie getestet, oder es wurde getestet und hat es nicht auf die Liste geschafft. Die Tests liefen ausserhalb von TradingView auf einer anderen Datenquelle; dieser Text nennt deshalb keine Prozentzahlen daraus. Schau stattdessen auf die Prüftabelle in deinem Chart.
- Bekannte Schwäche: Der übliche Bereich ist in ruhigen Märkten eher zu schmal und in bewegten eher zu breit.
- Zusammen als Gruppe beurteilt, haben 14 der Aktien auf der Liste nicht jede Prüfung bestanden, die die ersten zehn Symbole bestanden haben: GOOGL, AVGO, LLY, BRK.B, WMT, JPM, MU, V, AMD, XOM, JNJ, MA, ABBV und COST. Sie stehen auf der Liste, weil jede von ihnen die Regel oben für sich allein erfüllt hat. Im ersten Zeitraum war ihr üblicher Bereich in ruhigen Märkten zu schmal und in bewegten zu breit. Im zweiten lagen von den Schlusskursen ausserhalb des weiten Bereichs zu viele darüber und nicht darunter.
- Die Tests waren nicht blind. Die Testjahre waren schon aus früheren Studien bekannt, und in einer davon wurde die Formel gewählt, an Kursen aller Symbole auf der Liste ausser DIA.
- Die Tests zeigen nicht, dass diese Methode eine einfachere schlägt. Im ersten Test, dem einzigen mit einem Vergleich, schnitten andere übliche Volatilitätsmethoden, gleich an der eigenen Geschichte des Charts skaliert, etwa gleich gut ab.
- Ein Stopp an der Grenze des üblichen Bereichs ist vor gewöhnlichen Schwankungen nicht sicher: Der Bereich ist für den Schlusskurs am fünften Tag bemessen, nicht für die Tage davor.
- Ein einzelnes Symbol streut. Über 250 Fenster eines einzelnen Symbols können die gemessenen Anteile weit von den Zielen entfernt liegen. Ein Platz auf der Liste sagt deshalb wenig über eine einzelne Aktie: Die Toleranz ist weit, kleinere Fehler bleiben unbemerkt, und die Prognose muss dort nicht gut sein. Die ersten zehn stehen nur wegen ihres Ergebnisses als Gruppe auf der Liste; nach der Regel für die anderen Aktien stünden nicht alle von ihnen darauf.

Die getesteten Firmen sind heute gross; Firmen, die geschrumpft sind oder dekotiert wurden, fehlen.

### Nach dem Test weggelassen

Eine Tabelle mit Stopp-Wahrscheinlichkeiten wurde mit vorher festgelegten Kriterien getestet und ist durchgefallen. Sie ist nicht im Skript, und das Skript zeigt keine Wahrscheinlichkeit, dass ein Stopp erreicht wird.

### Grenzen

- Nur abgeschlossene Tagesbalken. Aus dem laufenden Balken wird nichts berechnet, und kein Bereich ändert sich, nachdem sein Balken geschlossen hat. Bei unserer Prüfung bestätigte TradingView einen Tagesbalken erst einige Zeit nach Börsenschluss und vor der nächsten Eröffnung; die Werte eines Tages können deshalb verspätet erscheinen.
- Daten: Das Symbol des Charts und SPY (nur als US-Handelskalender) werden ohne Vorausblick (lookahead) abgerufen.
- Nur gewöhnliche Tagescharts; sonst zeigt es einen Hinweis und rechnet nichts.
- Märkte. Auf der Liste des Skripts stehen die Symbole, auf denen die Methode einen Test an vergangenen Tageskursen bestanden hat, siehe oben. Bei allem anderen rechnet die Methode weiter, und das Skript zeigt «Dieses Symbol steht nicht auf der Liste der getesteten Symbole» und seine Zahlen, aber ohne Statusfarben: keine Hintergrundfarbe, und die Warnungen in Grau. Krypto bekommt einen eigenen Hinweis: Es wird jeden Tag gehandelt, 5 Tagesbalken sind also keine Handelswoche.
- Quartalszahlen werden markiert, nicht eingerechnet: Die Bewegung kann dann viel grösser sein als die Bereiche. Die Markierung schaut bis zum Tag nach dem fünften Handelstag und nutzt den heute bekannten Termin. ETFs haben keinen.
- Kurslücken: Ein Stopp kann schlechter ausgeführt werden als sein Preis.
- Berechnet werden die letzten 1'500 Tagesbalken. Ein Symbol braucht 527 Tagesbalken bis zum ersten Bereich; bis dahin zeigt das Skript «Kalibriert noch».
- Prognose, Vielfache und Prüftabelle rechnen mit dividendenbereinigten Kursen, unabhängig von der Einstellung des Charts; die Linien liegen auf den Kursen des Charts.
- Die Daten von TradingView weichen von denen der Tests ab. Vergangene Abdeckung garantiert keine künftige.

Nur zur Information und Bildung. Keine Anlageberatung und keine Empfehlung, etwas zu kaufen oder zu verkaufen. Beim Handeln kann mehr verloren gehen als der Abstand zum Stopp. Für deine Entscheidungen und Positionsgrössen bist du selbst verantwortlich.
