# WeekBand Risk Tool (WeekBand Chart-Calibrated)

## English (TradingView)

The text for TradingView, in TradingView's markup.

```text
WeekBand Chart-Calibrated shows how far a price has usually moved over the next 5 trading days, and what that means for your stop and your position size. It is a risk tool. It does not tell you when to buy or sell, and it does not predict direction.

[b]What you see[/b]

[list]
[*]Typical range and wide range. Two bands around the last daily close for the coming 5 trading days. The typical range (±1σ) is built to hold about 68 % of the closes 5 days later, the wide range (±2σ) about 95 %. These are targets, not results; the audit table shows what was measured on your symbol. The dashed lines are today's ranges, drawn 5 bars ahead. The ranges are about that closing price, not about the way there: within the 5 days the price reaches an edge more often than it closes outside it.
[*]Date of the forecast. A label under the ranges and the first row of the table say which close the forecast belongs to. If a newer daily bar has closed without a forecast, or a US stock has no bar for the market's latest session (a thinly traded stock on a day without a trade), both say that it is out of date, the dashed ranges turn grey and no position size is shown.
[*]Bands on past bars. The solid bands are the ranges that were made 5 bars earlier, drawn on the bar where their 5 days end. You can compare every past close with the range that had been given for it. They are shifted on purpose and are not today's ranges.
[*]Position size. From your account, your risk in percent and the distance to your stop; with no stop typed, the edge of the typical range is used. The entry is the price you plan, or the last close if you type none. The table always names the side, the entry and the stop it was worked out for: check them when you change the symbol, because TradingView keeps the prices you typed. The size is set so that the loss at your stop is about the risk you set or less, before costs; a gap or slippage past the stop can make it larger. It is rounded down to the smallest tradable size (whole shares for stocks) and never costs more than your account. When the account sets the limit, the script says "Size limited by account, not by risk" and shows the loss at your stop for the size it shows, which is then smaller than the risk you set. Value and loss are shown in your account currency; for a symbol quoted in another currency, the value in that currency is in the tooltip.
[*]Band audit table. For the symbol on your chart and its last 250 daily bars: how often the close 5 bars later was inside each range, and how often a daily low reached the lower edge of the typical range (with the direction set to Short: how often a daily high reached the upper edge). The table names the target next to the two shares inside the ranges; the edge has none. A poor number is shown like a good one. Nothing is hidden or coloured by how good it is.
[*]Swings compared with the symbol's own past. Today's forecast against the previous 756 daily forecasts of the same symbol, about 3 years: lower than normal (below the 25th percentile), normal, higher than normal (above the 75th), much higher than normal (above the 95th). Also shown as background colour, except in the plain Simple view.
[*]Earnings note when a report falls inside the 5-day window ("The range may be too narrow"); a stock without a known date says so in grey. ETFs and crypto report no earnings and get no earnings row.
[/list]

The Simple view (default) says all this in sentences, in English or German, and keeps the chart light: the typical range only, a short audit table with two measured shares, no background colour. "Simple + full chart" adds the wide range, the background colour and the long audit table. The Standard view adds the numbers: forecast volatility and the edges of the typical range, labelled "Range low" and "Range high". The script draws no stop and no target of its own. The only stop on the chart is the one you type. A watchlist of up to 20 symbols can be switched on in the settings. TradingView's alert window offers three alerts: band touched, swings turn much higher than normal, earnings ahead. They need a paid TradingView plan: the free Basic plan allows no alerts from scripts (as of 23 December 2026).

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

[b]What was tried and left out[/b]

[list]
[*]Stop probabilities. A table giving the chance that a stop is hit within 1, 5 or 20 days was built and tested against criteria fixed beforehand. It failed. It is not in the script, and the script shows no probability of a stop being hit.
[/list]

[b]How to use it[/b]

[list=1]
[*]Open a daily chart (1D) with candles, bars or a line.
[*]In the settings, under Risk, enter your account size, its currency and the risk per position in percent. Choose Long or Short.
[*]Type your stop, and your planned entry if it differs from the last close.
[*]Read the size, and compare your stop with the typical range shown above it. Then look at the audit table to see how the bands did on this symbol.
[/list]

Set alerts to "Once Per Bar Close". TradingView shows a general note there that a script like this can repaint. The three alerts use closed daily bars only.

Language: the Simple view can be switched to German. Every German text is the translation of the English text you see with Language set to English, and the input names carry both languages ("Your stop / Dein Stopp").

[b]Limits[/b]

[list]
[*]Closed daily bars only. Nothing is calculated from the bar that is still trading, and no range changes after its bar has closed. When we checked, TradingView confirmed a daily bar some time after the close and before the next open, so a day's values can appear late. Until then the script shows the previous day's values with their date.
[*]Data requests: the chart's symbol, the watchlist's symbols and SPY (only as the US trading calendar) are requested without lookahead.
[*]Standard daily charts only. On other timeframes and on Heikin Ashi, Renko and similar charts it shows a note and calculates nothing.
[*]Markets. The script's list names the symbols on which the method passed a test on past daily prices, see above. On everything else the method still calculates, and the script shows "This symbol is not on the list of tested symbols" with its numbers, but without the background colour. Crypto gets a note of its own: it trades every day, so 5 daily bars are not a trading week.
[*]Earnings are flagged, not modelled. The ranges know nothing about a report and a move on earnings can be much larger. The flag looks from the last closed bar to the day after the fifth trading day, so it can include a sixth session. ETFs have no date. The date is the one known today; past bars do not show what was known then.
[*]Gaps. A stop can be filled worse than its price, so the loss can be larger than the risk you set.
[*]The script calculates the last 1,500 daily bars. A higher "Calculated bars" setting adds nothing. A symbol needs 527 daily bars before the first range; until then the script says "Calibrating". The comparison with its own past needs 252 forecasts.
[*]Dividends. The forecast, the multiples and the audit table use dividend-adjusted prices whatever your chart's setting is. The lines are drawn on the prices your chart shows. On an unadjusted chart a candle can cross a band on an ex-dividend day without the table counting it.
[*]The end date of the ranges leaves out the planned US market holidays for US stocks and ETFs. An unplanned closure makes it one trading day early. For futures and all other markets it follows TradingView's calendar, which can miss a holiday: the date is then one trading day off.
[*]TradingView's data differ from those of the tests, so the values on your chart can differ from the tested ones. Past coverage does not guarantee future coverage.
[/list]

[b]Why it is different[/b]

Volatility bands are common. This one sizes its bands on your chart's own finished weeks, says what it aims at, and keeps checking itself on the same chart with the audit table, poor numbers included. The position size ties the bands to the two things a beginner controls before a trade: where the stop is and how large the position is.

For information and education only. This is not investment advice and not a recommendation to buy or sell anything. The script measures past price ranges. Trading can lose more than the stop distance. You are responsible for your own decisions and position sizes.
```

## Deutsch

**WeekBand Chart-Calibrated** zeigt, wie weit sich ein Kurs in den nächsten 5 Handelstagen üblicherweise bewegt hat und was das für deinen Stopp und deine Positionsgrösse heisst. Es ist ein Risikowerkzeug. Es sagt nicht, wann du kaufen oder verkaufen sollst, und es sagt keine Richtung voraus.

### Was du siehst

- **Üblicher und weiter Bereich.** Zwei Bänder um den letzten Tagesschlusskurs für die kommenden 5 Handelstage. Der übliche Bereich (±1σ) ist gebaut, um etwa 68 % der Schlusskurse 5 Tage später zu halten, der weite Bereich (±2σ) etwa 95 %. Das sind Ziele, keine Ergebnisse; die Prüftabelle zeigt, was bei deinem Symbol gemessen wurde. Die gestrichelten Linien sind die heutigen Bereiche, 5 Balken nach vorn gezeichnet. Die Bereiche gelten für diesen Schlusskurs, nicht für den Weg dorthin: Innerhalb der 5 Tage erreicht der Kurs eine Grenze öfter, als er ausserhalb schliesst.
- **Datum der Prognose.** Ein Etikett unter den Bereichen und die erste Zeile der Tabelle sagen, zu welchem Schlusskurs die Prognose gehört. Hat ein neuerer Tagesbalken ohne Prognose geschlossen oder hat eine US-Aktie für den letzten Handelstag gar keinen Balken (eine wenig gehandelte Aktie an einem Tag ohne Handel), steht dort, dass sie veraltet ist, die gestrichelten Bereiche werden grau, und es wird keine Positionsgrösse gezeigt.
- **Bänder auf vergangenen Balken.** Die durchgezogenen Bänder sind die Bereiche, die 5 Balken vorher berechnet wurden, gezeichnet auf dem Balken, an dem ihre 5 Tage enden. So lässt sich jeder vergangene Schlusskurs mit dem Bereich vergleichen, der für ihn galt. Sie sind absichtlich verschoben und nicht die heutigen Bereiche.
- **Positionsgrösse.** Aus Konto, Risiko in Prozent und Abstand zu deinem Stopp; ohne eingegebenen Stopp gilt die Grenze des üblichen Bereichs. Der Einstieg ist dein geplanter Kurs, oder der letzte Schlusskurs, wenn du keinen eingibst. Die Tabelle nennt immer die Richtung, den Einstieg und den Stopp, für die sie gilt: Prüfe sie, wenn du das Symbol wechselst, denn TradingView behält die eingegebenen Preise. Die Grösse ist so gewählt, dass der Verlust an deinem Stopp etwa dem eingestellten Risiko entspricht oder kleiner ist, vor Kosten; eine Kurslücke oder Slippage über den Stopp hinaus kann ihn grösser machen. Sie wird auf die kleinste handelbare Menge abgerundet (bei Aktien ganze Stücke) und kostet nie mehr als dein Konto. Begrenzt das Konto die Grösse, sagt das Skript «Grösse durch das Konto begrenzt, nicht durch das Risiko» und zeigt den Verlust an deinem Stopp für die gezeigte Grösse; er ist dann kleiner als das eingestellte Risiko. Wert und Verlust stehen in deiner Kontowährung; bei einem Symbol in einer anderen Währung steht der Wert in dieser Währung im Tooltip.
- **Band-Prüftabelle.** Für das Symbol im Chart und seine letzten 250 Tagesbalken: wie oft der Schlusskurs 5 Balken später im jeweiligen Bereich lag und wie oft ein Tagestief die untere Grenze des üblichen Bereichs erreichte (bei der Richtung Short: ein Tageshoch die obere). Neben den beiden Anteilen innerhalb der Bereiche steht das Ziel; für die Grenze gibt es keines. Eine schlechte Zahl steht da wie eine gute. Nichts wird ausgeblendet oder nach Güte eingefärbt.
- **Schwankung im Vergleich zur eigenen Vergangenheit.** Die heutige Prognose gegenüber den 756 vorherigen Tagesprognosen desselben Symbols, rund 3 Jahre: tiefer als normal (unter dem 25. Perzentil), normal, höher als normal (über dem 75.), viel höher als normal (über dem 95.). Auch als Hintergrundfarbe, ausser in der schlichten einfachen Ansicht.
- **Hinweis auf Quartalszahlen**, wenn ein Bericht in das 5-Tage-Fenster fällt («Der Bereich kann zu eng sein»); bei einer Aktie ohne bekannten Termin steht das in Grau da. ETFs und Krypto haben keine Quartalszahlen und bekommen keine Zeile dazu.

Die einfache Ansicht (Voreinstellung) sagt das in Sätzen, auf Deutsch oder Englisch, und hält den Chart leicht: nur der übliche Bereich, eine kurze Prüftabelle mit zwei gemessenen Anteilen, keine Hintergrundfarbe. «Simple + full chart» ergänzt den weiten Bereich, die Hintergrundfarbe und die lange Prüftabelle. Die Standardansicht ergänzt die Zahlen: prognostizierte Volatilität und die Grenzen des üblichen Bereichs, beschriftet mit «Range low» und «Range high». Das Skript zeichnet keinen eigenen Stopp und kein Ziel. Der einzige Stopp im Chart ist der, den du eingibst. Eine Watchlist mit bis zu 20 Symbolen lässt sich in den Einstellungen einschalten. Im Alarmfenster von TradingView stehen drei Alarme zur Wahl: Band berührt, Schwankung wird viel höher als normal, Quartalszahlen stehen an. Dafür braucht es einen bezahlten TradingView-Plan: Der kostenlose Basic-Plan erlaubt keine Alarme aus Skripten (Stand 23. Dezember 2026).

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
- Die Tests zeigen nicht, dass diese Methode eine einfachere schlägt. Im ersten Test, dem einzigen der beiden mit einem Vergleich, schnitten andere übliche Volatilitätsmethoden, gleich an der eigenen Geschichte des Charts skaliert, etwa gleich gut ab.
- Ein Stopp an der Grenze des üblichen Bereichs ist vor gewöhnlichen Schwankungen nicht sicher: Der Bereich ist für den Schlusskurs am fünften Tag bemessen, nicht für die Tage davor.
- Ein einzelnes Symbol streut. Über 250 Fenster eines einzelnen Symbols können die gemessenen Anteile weit von den Zielen entfernt liegen. Ein Platz auf der Liste sagt deshalb wenig über eine einzelne Aktie: Die Toleranz ist weit, kleinere Fehler bleiben unbemerkt, und die Prognose muss dort nicht gut sein. Die ersten zehn stehen nur wegen ihres Ergebnisses als Gruppe auf der Liste; nach der Regel für die anderen Aktien stünden nicht alle von ihnen darauf.

Die getesteten Firmen sind heute gross; Firmen, die geschrumpft sind oder dekotiert wurden, fehlen.

### Was versucht und weggelassen wurde

- **Stopp-Wahrscheinlichkeiten.** Eine Tabelle, die angibt, mit welcher Wahrscheinlichkeit ein Stopp innert 1, 5 oder 20 Tagen erreicht wird, wurde gebaut und nach vorher festgelegten Kriterien getestet. Sie ist durchgefallen. Sie ist nicht im Skript, und das Skript zeigt keine Wahrscheinlichkeit, dass ein Stopp erreicht wird.

### So benutzt du es

1. Tageschart (1D) mit Kerzen, Balken oder Linie öffnen.
2. In den Einstellungen unter «Risk / Risiko» Kontogrösse, Kontowährung und Risiko pro Position in Prozent eingeben, Long oder Short wählen.
3. Deinen Stopp eingeben, und den geplanten Einstieg, falls er vom letzten Schlusskurs abweicht.
4. Die Grösse lesen und deinen Stopp mit dem üblichen Bereich darüber vergleichen. Dann in der Prüftabelle nachsehen, wie die Bänder bei diesem Symbol abgeschnitten haben.

Alarme auf «Einmal pro Balkenschluss» stellen. TradingView zeigt dort einen allgemeinen Hinweis, dass ein solches Skript nachträglich neu zeichnen kann. Die drei Alarme benutzen nur abgeschlossene Tagesbalken.

### Grenzen

- Nur abgeschlossene Tagesbalken. Aus dem laufenden Balken wird nichts berechnet, und kein Bereich ändert sich, nachdem sein Balken geschlossen hat. Bei unserer Prüfung bestätigte TradingView einen Tagesbalken erst einige Zeit nach Börsenschluss und vor der nächsten Eröffnung; die Werte eines Tages können deshalb verspätet erscheinen. Bis dahin zeigt das Skript die Werte des Vortags mit Datum.
- Daten: Das Symbol des Charts, die Symbole der Watchlist und SPY (nur als US-Handelskalender) werden ohne Vorausblick (lookahead) abgerufen.
- Nur gewöhnliche Tagescharts. In anderen Zeiteinheiten und auf Heikin Ashi, Renko und ähnlichen Charts zeigt es einen Hinweis und rechnet nichts.
- Märkte. Auf der Liste des Skripts stehen die Symbole, auf denen die Methode einen Test an vergangenen Tageskursen bestanden hat, siehe oben. Bei allem anderen rechnet die Methode weiter, und das Skript zeigt «Dieses Symbol steht nicht auf der Liste der getesteten Symbole» und seine Zahlen, aber ohne Hintergrundfarbe. Krypto bekommt einen eigenen Hinweis: Es wird jeden Tag gehandelt, 5 Tagesbalken sind also keine Handelswoche.
- Quartalszahlen werden markiert, nicht eingerechnet. Die Bereiche wissen nichts von einem Bericht, und die Bewegung kann dann viel grösser sein. Die Markierung schaut vom letzten abgeschlossenen Balken bis zum Tag nach dem fünften Handelstag, kann also einen sechsten Handelstag erfassen. ETFs haben keinen Termin. Der Termin ist der heute bekannte; vergangene Balken zeigen nicht, was damals bekannt war.
- Kurslücken. Ein Stopp kann schlechter ausgeführt werden als sein Preis, der Verlust also grösser sein als das eingestellte Risiko.
- Das Skript berechnet die letzten 1'500 Tagesbalken. Ein höherer Wert bei «Calculated bars» bringt nichts. Ein Symbol braucht 527 Tagesbalken bis zum ersten Bereich; bis dahin zeigt das Skript «Kalibriert noch». Der Vergleich mit der eigenen Vergangenheit braucht 252 Prognosen.
- Dividenden. Prognose, Vielfache und Prüftabelle rechnen mit dividendenbereinigten Kursen, unabhängig von der Einstellung des Charts. Die Linien liegen auf den Kursen, die dein Chart zeigt. In einem unbereinigten Chart kann eine Kerze an einem Ex-Dividenden-Tag ein Band kreuzen, ohne dass die Tabelle es zählt.
- Das Enddatum der Bereiche lässt bei US-Aktien und US-ETFs die geplanten Börsenfeiertage aus. Nach einer ungeplanten Schliessung liegt es einen Handelstag zu früh. Bei Futures und allen anderen Märkten folgt es dem Kalender von TradingView. Dort kann ein Feiertag fehlen, dann liegt das Datum einen Handelstag daneben.
- Die Daten von TradingView weichen von denen der Tests ab; die Werte in deinem Chart können deshalb von den getesteten abweichen. Vergangene Abdeckung garantiert keine künftige.

Nur zur Information und Bildung. Keine Anlageberatung und keine Empfehlung, etwas zu kaufen oder zu verkaufen. Das Skript misst vergangene Kursspannen. Beim Handeln kann mehr verloren gehen als der Abstand zum Stopp. Für deine Entscheidungen und Positionsgrössen bist du selbst verantwortlich.
