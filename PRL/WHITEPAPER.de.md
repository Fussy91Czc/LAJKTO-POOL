# LAJKTO FAIR PAY: Technische und wirtschaftliche Zusammenfassung

**Dokumentversion 1.4.2 · 03.12.2026**  
[Vollständiges englisches Whitepaper](WHITEPAPER.md) · [Tschechisch](WHITEPAPER.cs.md) · [Live-Pool](https://lajkto.eu/pool/prl/?mode=fairpay&lang=de) · [API](API.md)

FAIR PAY ist ein freiwilliges alternatives Modell zur Verteilung tatsächlicher Pearl-Blockbelohnungen. Es ist weder PPS noch eine Renditegarantie und erzeugt keine zusätzlichen Belohnungen.

## Verteilung (v0.7.2)

82,5 % werden gleichmäßig unter den berechtigten Wallets verteilt, 10 % gehen als zusätzlicher Bonus an den tatsächlichen Blockfinder, 7,5 % an den Pool. Ist der Finder berechtigt, erhält er beide Anteile. Ohne berechtigte Wallets bleibt der gleiche Anteil in der Reserve. Rundungsreste sind kein zusätzliches Betreibereinkommen.

Für die tatsächliche Blockbelohnung R in Grains (1 PRL = 100.000.000 Grains) und N berechtigte Wallets gilt ganzzahlig:

    Pool = floor(750 R / 10000)
    Bonus = floor(1000 R / 10000)
    Gleichbudget = floor(8250 R / 10000)
    Gleichanteil = floor(Gleichbudget / N), wenn N > 0, sonst 0.

Poolgebühr, alle Wallet-Ansprüche und Reserve ergeben zusammen exakt R. Bei 25 berechtigten Wallets beträgt der nominelle Gleichanteil 3,3 %, der Anteil eines berechtigten Finders 13,3 % der tatsächlichen Belohnung. Es wird keine Blockhöhe oder Blockbelohnung erfunden.

## Berechtigung und Wirtschaftlichkeit

Mindestens 15 TH/s, 60 Minuten nachgewiesene aktive Arbeit und ein höchstens 120 Sekunden alter verifizierter Share. Gleichzeitige Worker einer Wallet vervielfachen die Aktivitätszeit nicht. Bei einer Share-Lücke über 120 Sekunden beginnt die Aktivitätsepoche neu.

Für einen berechtigten Miner mit Hashrate-Anteil p = h/H beträgt der erwartete Belohnungsanteil unter konstanten Bedingungen 0,825/N + 0,10p. Ein hypothetischer proportionaler Pool mit gleicher Gebühr zahlt im Erwartungswert 0,925p. FAIR PAY begünstigt in diesem Vergleich kleinere Anteile p < 1/N und benachteiligt größere Anteile p > 1/N. Es ist keine universelle wirtschaftliche Verbesserung.

Bei neun Wallets mit je 15 TH/s und einer mit 110 TH/s (245 TH/s insgesamt, alle qualifiziert) erhält jede kleine Wallet im Erwartungswert 8,86224 % statt 5,66327 % bei proportionaler Verteilung mit gleicher Gebühr. Die große Wallet erhält 12,73980 % statt 41,53061 %. Diese hypothetische Verteilung ist keine Prognose realer Einnahmen.

Betrieb und Netzwerkgebühren werden aus dem 7,5%-Anteil finanziert. Findet der Pool keine Blöcke, entstehen keine neuen Blockansprüche. Mindestzahlung FAIR PAY: 0,5 PRL; Blockreife: 100 Bestätigungen. Separates SOLO (v0.7.1): 0,25 % Gebühr, nominell 99,75 % direkte Coinbase-Zahlung an den Finder, ohne FAIR-PAY-Qualifikation.

## Wirtschaftliche Skalierung und geplante Bonuskampagne (nicht aktiv)

### Referenz und Annahmen

[**PearlSonar**](https://pearlsonar.com/pools), abgerufen am 30.11.2026, angezeigte Blockhöhe 150.554: geschätzte Netzleistung 98,16 EH/s, 443 Blöcke und 943.945 PRL Emission in 24 Stunden. Die Quelle nennt eine Abdeckung von 98 % auf gelisteten Pools; wir verwenden ihre Schätzung wie berichtet. [Pearlchain.live](https://pearlchain.live/hashrate) erklärt die äquivalente Arbeitsrate und Schwierigkeitsanpassung. Die Werte sind keine Konstanten. [Gespeicherte Eingaben](economic_snapshot.json) · [Berechnungsmodell](fairpay_economics.py).

Die daraus abgeleitete mittlere Emission pro Block beträgt 2.130,801354 PRL, KEINE erfundene feste Blocksubvention oder garantierte Belohnung. Es gilt stets die tatsächliche akzeptierte Blockbelohnung. Modell: 30 Tage, konstante Emission I, 443 Blöcke/Tag D, Netzleistung G = 98.160.000 TH/s einschließlich Pool, N dauerhaft berechtigte Wallets, Poolleistung H = N * a, individuelle Leistung h. Preise und Kosten sind illustrative Eingaben (37 CZK/PRL, 5 CZK/kWh, 100 W Systemverbrauch); Vergleichspool: 1 % Gebühr.

    Erwartete Blöcke in T Tagen = T * D * H / G
    P(mindestens ein Block) ≈ 1 - exp(-erwartete Blöcke)
    Gleichanteil = T * I/G * 0,825 * a
    Finder-Erwartungswert = T * I/G * 0,10 * h
    PROP-Vergleich = T * I/G * 0,99 * h
    Betreibergebühr = T * I/G * 0,075 * H

Erwartungswerte sind keine Auszahlungszusagen. Das Modell ignoriert unter anderem Ausfälle, Änderungen der Netzschwierigkeit, Orphaning, Kosten und Rundung.

### Geplante Anreize, separat von aktiven Blockbelohnungen

| FAIR-PAY-Gesamtleistung | Gemeinschaftsfonds pro Tag | Maximal in 30 Tagen |
|---|---:|---:|
| Unter 5 PH/s (5.000 TH/s) | 1 PRL | 30 PRL |
| Ab 5 PH/s bis unter 50 PH/s | 3 PRL | 90 PRL |
| 50–100 PH/s einschließlich | 5 PRL | 150 PRL |
| Über 100 PH/s | 10 PRL | 300 PRL |

Unter 5.000 TH/s (5 PH/s) beträgt der Gemeinschaftsfonds 1 PRL pro Tag, ab einschließlich 5 PH/s 3 PRL pro Tag. Maßgeblich ist die verifizierte mittlere FAIR-PAY-Gesamtleistung eines abgeschlossenen UTC-Tages ohne SOLO. Kurze Leistungsspitzen und rückwirkende Kürzungen bereits erworbener Ansprüche sind ausgeschlossen. Dies ändert weder Blockbelohnungen noch den separaten Leistungsbonus. Die Kampagne bleibt bis zur gesicherten Finanzierung und verifizierten Abrechnung deaktiviert.

Bei 5 PH/s erwartet das Referenzmodell über 30 Tage 108,18 PRL Gebühren gegenüber 90 PRL Gemeinschaftsbonus bei täglicher Auszahlung: 18,18 PRL erwarteter Überschuss vor Betriebskosten. Die Wahrscheinlichkeit mindestens eines Blocks liegt bei etwa 49,2 %, die Finanzierung darf also nicht von einem rechtzeitigen Blockfund abhängen.

Bei 50 TH/s erwartet das Modell in 30 Tagen 1,08 PRL Gebühren gegenüber 30 PRL Startfonds: 28,92 PRL Defizit vor Kosten. Im Erwartungswert decken die Gebühren 1 PRL pro Tag ab etwa 1,39 PH/s vor Kosten und separaten Anreizen. 56 PRL zweckgebundene Mittel reichen ohne Nachschub für 56 Starttage oder 18 volle Tage zu 3 PRL, jeweils vor Transaktionsgebühren.

Der Fonds wird unter berechtigten Teilnehmern gleichmäßig geteilt; keine Teilnehmer bedeutet keine Zuteilung. Höchste passende Stufe, nicht kumulativ. Kein automatischer Übertrag angenommen. Zusätzlich vorgeschlagene individuelle Leistungsboni:

| Individuelle Leistung | Bonus/Tag | Maximal/30 Tage |
|---|---:|---:|
| Bis 80 TH/s einschließlich | 0 | 0 |
| Über 80 bis 500 TH/s einschließlich | 0,05 PRL | 1,5 PRL |
| Über 500 TH/s | 0,1 PRL | 3 PRL |

Jede berechtigte Wallet über 500 TH/s erhält bei aktiver Kampagne und erfüllten Bedingungen die höchste nominelle Stufe von 0,1 PRL/Tag, ohne obere individuelle Leistungsgrenze (z. B. 501, 1.000 oder 10.000 TH/s). Die Obergrenze betrifft den Bonusbetrag, nicht die Rechenleistung. Kein kumulativer Bonus. Obergrenze je Teilnehmer: 0,1 PRL/Tag. Nur bis einschließlich 500 PH/s Gesamtleistung des FAIR-PAY-Pools; darüber entfällt der Leistungsbonus, nicht der Gemeinschaftsfonds. Vorgeschlagen ist der verifizierte Durchschnitt eines abgeschlossenen UTC-Tages; die Tagesqualifikation, Personenprüfung, Finanzierung und Abrechnung sind noch nicht fertig. Beide Kampagnen sind deaktiviert. Miner-Ansprüche und nicht zugeteilte Blockreserven sind keine Werbemittel. Garantierte Verpflichtungen müssen vollständig vorfinanziert werden. Eine eventuelle Deckelung muss vor der Teilnahme offengelegt werden, nicht rückwirkend. Ein Budgetlimit aus real verfügbaren Gebühren ist eine Schutzoption, keine aktive Regel.

### Skalierung bei 15 TH/s pro Wallet

| Berechtigte Wallets | Pool PH/s | Erwartete Blöcke/30 Tage | P(≥1 Block) | Gebühr PRL | Gemeinschaftsfonds PRL | Gebühr minus Fonds PRL |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 0,150 | 0,020 | 2,01% | 3,25 | 30 | -26,75 |
| 100 | 1,500 | 0,203 | 18,38% | 32,46 | 30 | 2,46 |
| 500 | 7,500 | 1,015 | 63,78% | 162,28 | 90 | 72,28 |
| 1.000 | 15,000 | 2,031 | 86,88% | 324,55 | 90 | 234,55 |
| 1.500 | 22,500 | 3,046 | 95,25% | 486,83 | 90 | 396,83 |
| 10.000 | 150,000 | 20,309 | >99.99% | 3.245,53 | 300 | 2.945,53 |
| 50.000 | 750,000 | 101,543 | >99.99% | 16.227,66 | 300 | 15.927,66 |
| 100.000 | 1.500,000 | 203,087 | >99.99% | 32.455,32 | 300 | 32.155,32 |

Ein erwarteter Block in 30 Tagen benötigt ca. 7,386 PH/s; die Chance beträgt dann nur 63,2 %. Für 95 % ca. 22,126 PH/s. Eine mittlere Referenzblockgebühr beträgt 159,81 PRL. Ein solcher tatsächlich akzeptierter und abgerechneter Block könnte den Fonds von 90 oder 150 PRL decken, nicht 300 PRL. Zwei könnten 300 PRL vor sonstigen Kosten decken. Bei konstantem Durchschnitt bleibt der erwartete Gleichanteil pro Miner und Monat gleich: Mehr Wallets bedeuten kleinere Anteile je Block, aber proportional mehr erwartete Blöcke.

### 50.000 berechtigte Wallets

| Mittel TH/s | Pool PH/s | Blöcke/Tag | Blöcke/30 Tage | Gebühr PRL/30 Tage |
| --- | ---: | ---: | ---: | ---: |
| 15 | 750 | 3,38 | 101,54 | 16.227,66 |
| 30 | 1.500 | 6,77 | 203,09 | 32.455,32 |
| 40 | 2.000 | 9,03 | 270,78 | 43.273,76 |
| 60 | 3.000 | 13,54 | 406,17 | 64.910,64 |
| 110 | 5.500 | 24,82 | 744,65 | 119.002,85 |

Pro Block erhält eine berechtigte Wallet 0,00165 % der tatsächlichen Belohnung, beim Referenzmittel 0,03515822 PRL. Monatliche Erwartungswerte in PRL einschließlich Finder-Erwartung, ohne Werbeboni:

| Mittel TH/s | 15 TH/s | 30 TH/s | 60 TH/s |
| --- | ---: | ---: | ---: |
| 15 | 4,00 | n/a | n/a |
| 30 | 7,57 | 8,01 | 8,87 |
| 40 | 9,95 | 10,39 | 11,25 |
| 60 | 14,71 | 15,15 | 16,01 |
| 110 | 26,61 | 27,05 | 27,91 |

n/a: unmögliche Zusammensetzung bei exakt 15 TH/s Durchschnitt und mindestens 15 TH/s je berechtigter Wallet. Bei 50.000 Teilnehmern beträgt bereits die Mindestleistung 750 PH/s; der Leistungsbonus entfällt. Der geplante Gemeinschaftsfonds liefert höchstens 0,006 PRL je Wallet und 30 Tage.

### Vergleich bei 40 TH/s Durchschnitt und 2 EH/s Pool

| Miner TH/s | Gleichanteil PRL | Finder-Erwartung PRL | FAIR PAY PRL | Geplanter Bonus PRL | Gesamt CZK inkl. Bonus | 1% PROP CZK | FAIR PAY nach Strom CZK |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 9,5202 | 0,4327 | 9,9530 | 0,006 | 368,48 | 158,51 | 8,48 |
| 30 | 9,5202 | 0,8655 | 10,3857 | 0,006 | 384,49 | 317,02 | 24,49 |
| 40 | 9,5202 | 1,1540 | 10,6742 | 0,006 | 395,17 | 422,70 | 35,17 |
| 60 | 9,5202 | 1,7310 | 11,2512 | 0,006 | 416,52 | 634,05 | 56,52 |
| 110 | 9,5202 | 3,1734 | 12,6936 | 0,006 | 469,89 | 1.162,42 | 109,89 |

Die letzte Spalte enthält den hypothetisch finanzierten Bonus und nur Stromkosten (360 CZK/Monat). Ohne eigenen Finderbonus liegt eine 15-TH/s-Wallet bei erwarteter Poolblockzahl und finanziertem Gemeinschaftsbonus etwa -7,53 CZK nach Strom; die eigene monatliche Finderchance beträgt lediglich 0,203 %. Die tatsächliche Blockzahl schwankt. Ohne Werbeboni ist der erwartete FAIR-PAY-Bruttoertrag gegenüber einem 1%-PROP-Pool nur bei h ≤ (0,825/0,89)*a mindestens gleich hoch; bei a = 40 TH/s liegt die Grenze bei 37,08 TH/s. Höhere Leistung bedeutet nicht automatisch höhere relative Rentabilität. Hardwareverschleiß, Kühlung und weitere Kosten fehlen.

### Stresstest der Bonusfinanzierung

| Miner TH/s | Gebührenbeitrag PRL/Tag | Leistungsbonus PRL/Tag | Rest PRL/Tag |
| --- | ---: | ---: | ---: |
| 15 | 0,01082 | 0,00 | 0,01082 |
| 80 | 0,05770 | 0,00 | 0,05770 |
| 81 | 0,05842 | 0,05 | 0,00842 |
| 110 | 0,07934 | 0,05 | 0,02934 |
| 250 | 0,18031 | 0,05 | 0,13031 |
| 500 | 0,36061 | 0,05 | 0,31061 |
| 501 | 0,36134 | 0,10 | 0,26134 |
| 600 | 0,43274 | 0,10 | 0,33274 |
| 1.000 | 0,72123 | 0,10 | 0,62123 |

Bei Referenzausbeute werden 0,05 bzw. 0,1 PRL/Tag durch erwartete Gebühren ab ca. 69,33 bzw. 138,65 TH/s gedeckt. Die individuelle Teilnahmegrenze ist hiervon verschieden. Gruppen nahe 500 PH/s:

| TH/s je Wallet | Wallets | Pool PH/s | Gebühr PRL/30 Tage | Leistungsbonus PRL | Gemeinschaftsfonds PRL | Rest PRL | Rest bei −25% Ertrag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 33.333 | 499,995 | 10.818,33 | 0,00 | 300 | 10.518,33 | 7.813,75 |
| 81 | 6.172 | 499,932 | 10.816,97 | 9.258,00 | 300 | 1.258,97 | -1.445,27 |
| 85 | 5.882 | 499,970 | 10.817,79 | 8.823,00 | 300 | 1.694,79 | -1.009,66 |
| 110 | 4.545 | 499,950 | 10.817,36 | 6.817,50 | 300 | 3.699,86 | 995,52 |
| 600 | 833 | 499,800 | 10.814,11 | 2.499,00 | 300 | 8.015,11 | 5.311,58 |

Die letzte Spalte reduziert die erwartete Gebührenausbeute um 25 %, bei gleichen Bonusverpflichtungen. Selbst die neue Gebühr und die Leistungsgrenze garantieren keine Nachhaltigkeit. Nur tatsächlich verfügbare, bestätigte Mittel dürfen neue Verpflichtungen finanzieren. Bei 50.000 Wallets und 40 TH/s Mittelwert läge die modellierte Bruttogebühr bei 43.273,76 PRL/Monat; abzüglich Gemeinschaftsfonds 300 PRL blieben 42.973,76 PRL vor Betriebskosten, Gebühren, Reserven und Steuern. Das ist kein realisierter Gewinn. Neue zusätzliche Netzleistung erfordert einen größeren Nenner; bei 2 EH/s zusätzlicher Leistung sinkt die Schätzung um etwa 2 %. Die Teilnehmerzahl ist ein hypothetisches Szenario, kein Kapazitäts- oder Rentabilitätsnachweis. Die Kampagnen bleiben deaktiviert.

## DYNAMIC POOL FEE: öffentliche Verpflichtung

Ich, FussyCraft, Gründer von LAJKTO, verpflichte mich öffentlich, die Mining-Gemeinschaft am nachhaltigen Wachstum von LAJKTO FAIR PAY teilhaben zu lassen. Die derzeitige FAIR-PAY-Gebühr von 7,5 % dient der Finanzierung von Entwicklung, Betrieb, Netzwerkgebühren für Auszahlungen, finanzierten Bonusprogrammen und finanzieller Stabilität.

Sobald tatsächlich erzielte, bestätigte PRL-Gebühreneinnahmen den Poolbetrieb und die geltenden Bonusverpflichtungen nachhaltig decken, ausreichende finanzielle Reserven bestehen und das Betriebsergebnis positiv ist, wird LAJKTO die FAIR-PAY-Gebühr schrittweise auf einen Zielwert von **2 %** senken. Jede Senkung erhöht den gleichmäßig verteilten Anteil der tatsächlichen Blockbelohnung entsprechend. Der Finderbonus bleibt bei 10 %.

Die Entscheidung beruht auf tatsächlichen Finanzergebnissen, nicht auf hypothetischer Hashrate oder noch nicht realisierten Einnahmen. Die Gemeinschaft wird über die Prüfung, Gründe für etwaige Verzögerungen und jede beschlossene Änderung vor deren Inkrafttreten informiert. Es handelt sich um eine öffentliche bedingte Verpflichtung, nicht um eine Terminzusage oder garantierte Mining-Erträge.

**FussyCraft | Gründer von LAJKTO | 30. November 2026**

### Finanzielle Überprüfungsregel

Nach jedem abgeschlossenen 30-Tage-Zeitraum werden tatsächlich erzielte, gereifte und verfügbare PRL-Gebühren den dokumentierten Betriebs- und Netzwerkgebühren, Bonusverpflichtungen und angemessenen Betriebsreserven gegenübergestellt. Fremdwährungskosten werden nachvollziehbar umgerechnet. Auch die bei der jeweiligen Poolgröße vorgesehenen Boni müssen finanzierbar sein; eine bloße Deaktivierung der Kampagnen ist kein Nachweis der Selbstfinanzierung. Nicht realisierte Kursgewinne, externe Anschubfinanzierung allein, Miner-Ansprüche und nicht zugeteilte Blockreserven gelten nicht als Nachweis der Selbstfinanzierung.

Sobald ein nachhaltiger positiver Betriebsüberschuss und die Tragfähigkeit der nächstniedrigeren Gebühr unter konservativen Annahmen nachgewiesen sind, beginnt die schrittweise Senkung, normalerweise um 0,5 Prozentpunkte oder in kleineren tragfähigen Schritten, bis zum Ziel von 2 %. Bei Nichterfüllung werden Gründe veröffentlicht und die Prüfung wiederholt. Aggregierte Einnahmen, Kosten, Bonusfinanzierung, Reserven und Entscheidungen werden veröffentlicht, ohne private Angaben preiszugeben. Keine rückwirkenden Änderungen; keine stillschweigende Gebührenerhöhung. Eine außergewöhnliche spätere Änderung muss separat begründet und angekündigt werden.

| Phase (Beispiel) | Gleichanteil | Finder | Poolgebühr |
|---|---:|---:|---:|
| Aktive Regel | 82,5 % | 10 % | 7,5 % |
| Zwischenstufe | 83 % | 10 % | 7 % |
| Zwischenstufe | 85 % | 10 % | 5 % |
| Zwischenstufe | 87 % | 10 % | 3 % |
| Ziel | 88 % | 10 % | 2 % |

Die Beispiele sind kein Zeitplan. Änderungen müssen versioniert, getestet und vorab angekündigt werden. Die derzeitige Gebühr bleibt bei 7,5 %, SOLO bei 0,25 %. Beide Werbekampagnen bleiben bis zur gesicherten Finanzierung und verifizierten Abrechnung deaktiviert. Die Wirtschaftstabellen basieren weiterhin auf der aktiven Gebühr.

## FRIDAY COMMUNITY BONUS: öffentliche Verpflichtung

Ich, FussyCraft, Gründer von LAJKTO, verpflichte mich öffentlich, jeden Freitag **10 % des positiven, tatsächlich realisierten wöchentlichen Netto-Betriebsüberschusses von LAJKTO FAIR PAY** an seine aktiven, berechtigten Miner zurückzugeben.

Je mehr PRL nach allen berechtigten Betriebskosten und Verpflichtungen verbleiben, desto mehr erhält die aktive Mining-Gemeinschaft zurück. Dieser Bonus ist zusätzlich zu den normalen Blockbelohnungen, dem Finderbonus und den geplanten Tages- und Leistungsboni vorgesehen. Die Verpflichtung bleibt auch während der schrittweisen Senkung der Poolgebühr auf das Ziel von 2 % bestehen.

**FussyCraft | Gründer von LAJKTO | 30. November 2026**

### Abrechnungsregel

Nur tatsächlich erzielte, gereifte und verfügbare FAIR-PAY-Gebühren des abgeschlossenen Wochenzeitraums zählen. Dokumentierte Betriebskosten, Netzwerkgebühren, Bonusverpflichtungen, weitere Verbindlichkeiten und notwendige Reserveauffüllungen werden abgezogen. Vorherige Verluste und ungedeckte Verpflichtungen sind zu berücksichtigen. Keine prognostizierten Einnahmen, Miner-Ansprüche, nicht zugeteilten Blockreserven, Einlagen oder unrealisierten Kursgewinne. Einnahmen und Kosten nicht doppelt zählen.

Bei positivem Nettoüberschuss werden 10 % gleichmäßig unter **ausschließlich aktiven, berechtigten FAIR-PAY-Minern** verteilt; 90 % verbleiben beim Pool. Bei null oder negativem Überschuss entsteht kein neuer Bonus. Eine berechtigte Wallet je verifiziertem Teilnehmer. Inaktive historische Wallets, reine SOLO-Miner und doppelte Identitäten sind ausgeschlossen. Die normalen FAIR-PAY-Anforderungen von mindestens 15 TH/s und 60 Minuten nachgewiesener Aktivität gelten. Vorgeschlagen ist zusätzlich nachgewiesene Arbeit in der abgeschlossenen Woche und aktive Berechtigung am Freitag zur Abrechnung. Die genaue Zeit- und Personenprüfung muss vor Aktivierung veröffentlicht und umgesetzt werden.

Vorgeschlagener Zeitraum: Freitag 00:00 UTC bis zum nächsten Freitag 00:00 UTC. Abrechnung und Bekanntgabe am Freitag, einmal je Zeitraum, mit eingefrorener Berechtigung und Abrundung auf ganze Grains. Falls keine Wallet berechtigt ist, bleibt der Gemeinschaftsanteil für eine spätere berechtigte Abrechnung zweckgebunden; Rundungsreste ebenfalls. Keine doppelte Anrechnung oder Übernahme als Betreibereinnahme.

    W = floor(max(0, S) / 10)
    Anteil = floor(W / N), wenn N > 0, sonst 0

S ist der Nettoüberschuss in Grains, N die Anzahl berechtigter Wallets. W ist der Gemeinschaftsfonds. Die nachfolgenden Beispiele sind Nettoüberschüsse nach Abzügen, keine angenommenen Blockbelohnungen.

| Nettoüberschuss/Woche | Gemeinschaft (10 %) | Pool (90 %) |
|---:|---:|---:|
| 0 PRL | 0 PRL | 0 PRL |
| 100 PRL | 10 PRL | 90 PRL |
| 200 PRL | 20 PRL | 180 PRL |
| 1.000 PRL | 100 PRL | 900 PRL |

Bei 200 PRL Nettoüberschuss und 100 aktiven berechtigten Minern erhält jede Wallet 0,2 PRL vor Rundung. Aggregierte Wochenabrechnung, Abzüge, Bonus, Wallet-Anzahl und Auszahlungsstatus werden veröffentlicht, ohne private Daten offenzulegen. Eine Freitagsgutschrift ist keine bestätigte Blockchain-Zahlung. Kleine Ansprüche können bis zur bestehenden Mindestauszahlung von 0,5 PRL angesammelt werden. Der Wochenbonus muss auch bei der monatlichen Prüfung zur Gebührensenkung berücksichtigt werden.

**Status:** Öffentliche Verpflichtung veröffentlicht. Teilnehmerprüfung, getrennte Buchhaltung, Audit und Zahlungsintegration sind noch nicht produktiv. Keine automatischen Freitagszahlungen oder Gutschriften aktiv. Die bestehende Blockregel bleibt unverändert. Die bisherigen Wirtschaftstabellen zeigen Beträge vor diesem neuen Wochenbonus und weiteren Kosten, nicht den endgültigen Gewinn.

## Grenzen und Überprüfung

Das Ledger prüft Arbeit, verhindert die doppelte Anrechnung desselben kanonischen Nachweises und speichert blockbezogene Ansprüche. Stratum allein beweist jedoch weder die eindeutige Identität einer Person noch einer physischen GPU. Mehrere Wallets derselben Person sind ein wesentliches offenes Risiko; eine vollständige personenbezogene Durchsetzung ist nicht nachgewiesen.

Die dokumentierten Deployment-Tests meldeten 247 erfolgreiche Tests für FAIR PAY v0.7.0 und 251 für v0.7.1. Am 30.11.2026 bestanden vor der Gebührenänderung weitere 638 mathematische Vergleiche gegen die damalige Verteilungsfunktion v0.7.0. Die neue Regel v0.7.2 bestand 252 automatisierte Tests und wurde am 30.11.2026 erfolgreich bereitgestellt. Dies ist kein unabhängiges Audit. Bei der API-Prüfung meldeten beide Modi Betriebsbereitschaft, aber null Blöcke und Auszahlungen. Ein realer erfolgreicher Produktionszahlungszyklus unter der neuen Politik ist damit noch nicht belegt.

Das vollständige englische Whitepaper enthält Annahmen, Formelherleitungen, Rundung, Abrechnung, Risiken und ein reproduzierbares mathematisches Modell.

**LAJKTO FAIR PAY | Gemeinsam sind wir stark.**
