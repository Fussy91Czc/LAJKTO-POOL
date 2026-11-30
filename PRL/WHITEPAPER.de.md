# LAJKTO FAIR PAY: Technische und wirtschaftliche Zusammenfassung

**Dokumentversion 1.0.1 · 30.11.2026**  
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

## Grenzen und Überprüfung

Das Ledger prüft Arbeit, verhindert die doppelte Anrechnung desselben kanonischen Nachweises und speichert blockbezogene Ansprüche. Stratum allein beweist jedoch weder die eindeutige Identität einer Person noch einer physischen GPU. Mehrere Wallets derselben Person sind ein wesentliches offenes Risiko; eine vollständige personenbezogene Durchsetzung ist nicht nachgewiesen.

Die dokumentierten Deployment-Tests meldeten 247 erfolgreiche Tests für FAIR PAY v0.7.0 und 251 für v0.7.1. Am 30.11.2026 bestanden vor der Gebührenänderung weitere 638 mathematische Vergleiche gegen die damalige Verteilungsfunktion v0.7.0. Die neue Regel v0.7.2 bestand 252 automatisierte Tests und wurde am 30.11.2026 erfolgreich bereitgestellt. Dies ist kein unabhängiges Audit. Bei der API-Prüfung meldeten beide Modi Betriebsbereitschaft, aber null Blöcke und Auszahlungen. Ein realer erfolgreicher Produktionszahlungszyklus unter der neuen Politik ist damit noch nicht belegt.

Das vollständige englische Whitepaper enthält Annahmen, Formelherleitungen, Rundung, Abrechnung, Risiken und ein reproduzierbares mathematisches Modell.

**LAJKTO FAIR PAY | Gemeinsam sind wir stark.**
