# LAJKTO FAIR PAY: Technický a ekonomický whitepaper

**Verze dokumentu:** 1.4.2 · **Datum:** 3. 12. 2026  
**Provozovatel:** LAJKTO POOL · **FAIR PAY:** v0.7.2 · **SOLO:** v0.7.1

[Úplný anglický whitepaper](WHITEPAPER.md) · [Živý pool a pravidla](https://lajkto.eu/pool/prl/?mode=fairpay&lang=cs) · [API](API.md) · [Ověřitelný matematický model](fairpay_model.py)

## 1. Účel

FAIR PAY je dobrovolný alternativní model rozdělování odměn za skutečně nalezené bloky Pearl. Jeho cílem je umožnit menším těžařům, kteří splní podmínky, získat rovný podíl a současně zachovat individuální motivaci najít blok. Nevytváří další blokové odměny, neslibuje pevný výnos ani vyšší zisk všem. Nejde o nový konsenzus ani o PPS. Decentralizace je cíl, ne prokázaný výsledek.

## 2. Přesná pravidla a výpočet

Nechť R je skutečná kladná celočíselná odměna v nejmenších jednotkách (grains), kterou účetnictví eviduje pro síťově přijatý FAIR PAY blok. 1 PRL = 100 000 000 grains. E je neměnná množina způsobilých peněženek při nalezení bloku, N jejich počet a f ověřený nálezce.

| Složka | Podíl |
|---|---:|
| Rovné rozdělení | 82,5 % |
| Dodatečný bonus skutečnému nálezci | 10 % |
| Poplatek poolu | 7,5 % |

Přesný výpočet v celých grains, zaokrouhlení dolů:

    F = floor(750 R / 10000)
    B = floor(1000 R / 10000)
    Q = floor(8250 R / 10000)
    S = floor(Q / N), pokud N > 0; jinak 0
    A_i = S * 1(i je v E) + B * 1(i je f)
    U = R - F - sum(A_i)

F je poplatek, B bonus nálezce, Q rovný rozpočet, S rovný podíl jedné peněženky, A_i její celkový nárok, U nepřidělená rezerva. Vždy platí R = F + součet A_i + U a U >= 0. Rezerva včetně zaokrouhlovacích zbytků není dodatečným příjmem provozovatele. Pokud N = 0, rovná část zůstává v rezervě; nálezce a pool dostanou příslušné podíly. Dokument neslibuje automatické pozdější přerozdělení rezervy.

Způsobilý nálezce dostává obě složky. Nezpůsobilý nálezce má pouze bonus. Předchozí politiky 80/10/10 a 85/10/5 a již přiznané nároky se zpětně nemění.

### Příklady bez zaokrouhlovacích rozdílů

| Způsobilé peněženky | Rovný podíl | Způsobilý nálezce celkem |
|---:|---:|---:|
| 1 | 82,5 % | 92,5 % |
| 5 | 16,5 % | 26,5 % |
| 10 | 8,25 % | 18,25 % |
| 25 | 3,3 % | 13,3 % |
| 100 | 0,825 % | 10,825 % |

Jde o procenta skutečné odměny R, nikoliv vymyšlenou výši blokové odměny PRL. Nezpůsobilý nálezce dostává nominálně 10 %.

## 3. Kvalifikace

- Nejméně 15 TH/s na peněženku, z ověřené práce v posledních 3 600 sekundách doložené aktivity.
- Nejméně 60 minut ověřené aktivity.
- Poslední ověřený share nejvýše 120 sekund starý.

Aktivita se odvozuje z časových intervalů mezi ověřenými shares v rámci session. Překrývající se intervaly se sjednocují; souběžné workery na stejné peněžence nenásobí čas. Výpadek delší než 120 sekund mezi ověřenými shares peněženky resetuje epochu aktivity. Krátké výpadky neznamenají přiznání neověřené práce. Výkon všech workerů stejné peněženky se sčítá. Účetnictví vyžaduje ověřený důkaz nálezce, příslušný k danému bloku.

## 4. Ekonomická matematika

Pro srovnání předpokládejme stejné celkové výkony poolů, stejnou odměnu, stálé složení těžařů, kvalifikaci, srovnatelnou efektivitu práce a nezávislé nálezy. Zaokrouhlení nyní zanedbáme.

Nechť h_i je výkon těžaře, H součet výkonů všech těžařů v daném režimu (i nekvalifikovaných) a p_i = h_i / H jeho pravděpodobnost nalezení bloku při těchto předpokladech.

    FAIR_i = 0,825 * 1(i je způsobilý)/N + 0,10 * p_i
    PROP_i = 0,925 * p_i (hypotetický PROP s 7,5% poplatkem)

Pro způsobilého těžaře:

    FAIR_i - PROP_i = 0,825 * (1/N - p_i).

Menší než průměrný podíl výkonu (p_i < 1/N) znamená vyšší očekávaný podíl odměny oproti stejně zpoplatněnému PROP. Větší podíl výkonu znamená nižší očekávaný podíl. V rovnosti se modely shodují v očekávání. Nezpůsobilý těžař získává pouze očekávaný bonus nálezce.

Při jiném poplatku g konkurenčního PROP (g je desetinný podíl) platí očekávaný podíl (1-g)*p_i; rozdíl vůči FAIR PAY je 0,825/N - (0,90-g)*p_i. Nelze tedy tvrdit, že FAIR PAY překonává libovolný levnější pool. PPS navíc jinak rozděluje riziko: typicky platí za přijatou práci a nese riziko nálezů na straně provozovatele.

### Model: devět menších těžařů a jeden s 110 TH/s

Devět peněženek po 15 TH/s a jedna se 110 TH/s, všechny způsobilé. Celkem 245 TH/s a 10 peněženek. Jde o hypotetické rozložení výkonu, nikoliv skutečný stav poolu.

| Těžař | Podíl výkonu | FAIR PAY očekávaný podíl odměny | PROP při 7,5 % |
|---|---:|---:|---:|
| Každý z devíti menších | 6,12245 % | 8,86224 % | 5,66327 % |
| Jeden 110 TH/s | 44,89796 % | 12,73980 % | 41,53061 % |
| Všichni těžaři celkem | 100 % | 92,5 % | 92,5 % |

Zde menší peněženka získává v očekávání asi 1,565násobek podílu oproti stejně zpoplatněnému PROP. Větší přibližně 0,307násobek. Jde o podíly za shodných podmínek, ne slib reálných příjmů. Výkonnější těžař může racionálně upřednostnit jiný režim. FAIR PAY musí získat vlastní dobrovolnou komunitu; nelze spoléhat na účast velkých těžařů.

## 5. Výnosy, náhoda a provoz

Při stálých parametrech je očekávaný hrubý příjem na časovou jednotku roven očekávanému počtu bloků krát skutečná odměna krát očekávaný podíl. Rovný podíl je méně závislý na tom, zda konkrétní způsobilý těžař našel blok; nálezcovská složka zůstává náhodná. Nejde o záruku nižší volatility proti všem ostatním modelům. Pokud pool nenajde blok, nevznikne nová bloková odměna k přerozdělení.

Provozovatel má příjem ze 7,5 % skutečných odměn, z něhož financuje síťové poplatky za výplaty, infrastrukturu a provoz. Aktuální schválený poplatek za výplatní transakci je 0,0001 PRL, hrazený z podílu poolu. Nestačí-li příjmy na náklady, provozovatel může být ve ztrátě. Nebyl prokázán zaručený bod zvratu ani konkrétní výnos. Žádné slibované externí úroky nebo nové odměny z vkladů.

SOLO je oddělené na portu 34110 (FAIR PAY 34100). Nominálně 99,75 % odměny přímo nálezci v coinbase a 0,25 % poolu. Poplatek je celočíselně zaokrouhlen dolů. Bez kvalifikace FAIR PAY a bez jeho minimální výplaty. Zralost po 100 potvrzeních.

## 6. Účetnictví a výplaty

Ledger eviduje přijatou ověřenou práci, kontroluje platnost práce, session, režim a aktuální tip. Stejný kanonický důkaz nelze připsat dvakrát. Blok ukládá neměnný výpočet nároků s politikou, důkazem nálezce a kvalifikací. Auditní řetězec a databázová omezení jsou provozní kontroly, nikoli nezávislý externí audit. Zralost blokové odměny vyžaduje 100 potvrzení; při reorganizaci se dotčené nároky ruší či zmrazují podle stavu. Výplatní minimum FAIR PAY je 0,5 PRL. Samotné zaznamenání nároku není výplata. Počet potvrzení výplatní transakce (konfigurace 6) je odlišný od zralosti blokové odměny.

## 7. Omezení ochrany proti zneužití

Zamýšlené pravidlo je jedna aktivní FAIR PAY peněženka na účastníka. Aktuálně ověřená implementace účetnictví slučuje práci podle peněženky a brání dvojímu započtení stejného důkazu. Nedokáže ale samotným Stratum prokázat totožnost osoby ani jedinečnost fyzické GPU napříč různými adresami. Různé peněženky s odlišnými platnými shares mohou být posuzovány odděleně. Zneužití rozdělením identit je tedy významné otevřené riziko.

Další řešení musí zohlednit soukromí, chybné odmítnutí legitimních uživatelů, sdílené IP adresy a možnost odvolání. Nelze slibovat nasazenou ochranu podle osob bez samostatného ověření. Další rizika: nedostatek účastníků a bloků, kolísání obtížnosti a odměn, náklady, úschova do vypořádání, chyby softwaru, reorganizace i tržní volatilita.

## 8. Ověřený stav k 30. 11. 2026

Záznam nasazení FAIR PAY v0.7.0 uvádí 247 úspěšných automatizovaných testů. Následující nasazení SOLO v0.7.1 uvádí 251. Před změnou provize dne 30. 11. 2026 prošlo 638 porovnání aritmetiky proti tehdejší produkční distribuční funkci v0.7.0, s různými množinami způsobilých peněženek, nálezci, celočíselným zaokrouhlením a kontrolou zachování odměny. Nejde o nezávislý audit ani o těžbu skutečných testovacích bloků na hlavní síti. Nová politika v0.7.2 prošla 252 automatizovanými testy včetně obnovy starších pravidel a byla nasazena a ověřena 30. 11. 2026 v 08:51:42 UTC.

Při kontrole veřejného API oba režimy hlásily připravenost, aktivní těžbu a výplaty, aktuální statistiky, avšak nula nalezených bloků a vyplacených grains. Stav API zůstával development. Úspěšnou produkční výplatu z nových pravidel tato kontrola nedokládá. Je nutné ji prokázat skutečnými bloky a potvrzenými platbami.

## 9. Ekonomika růstu, rentabilita těžařů a navrhované bonusy

### 9.1 Opakovatelný referenční scénář

Zdroj: [PearlSonar – statistiky poolů](https://pearlsonar.com/pools), odečet 30. 11. 2026, zobrazená výška sítě 150 554. Poskytovatel uváděl odhad síťového výkonu **98,16 EH/s**, **443 bloků** a **943 945 PRL emise** za posledních 24 hodin. U výkonu uváděl pokrytí 98 % na sledovaných poolech; jde o převzatý odhad, nikoliv vlastní rekonstrukci celé sítě. [Pearlchain.live](https://pearlchain.live/hashrate) vysvětluje ekvivalentní jednotky práce a přizpůsobování obtížnosti. Čísla se mění. Přesné vstupy ukládáme do [economic_snapshot.json](economic_snapshot.json), přepočet umožňuje [fairpay_economics.py](fairpay_economics.py).

Emise dělená počtem bloků dává **2 130,801354 PRL na blok v průměru**. Jde o odvozenou průměrnou emisi, NIKOLIV o smyšlenou pevnou blokovou odměnu, garanci nebo pozorovaný blok LAJKTO. Skutečná coinbase může být odlišná, mimo jiné kvůli poplatkům. Účetnictví vždy pracuje se skutečnou odměnou přijatého bloku.

Předpokládáme 30 dní, neměnný síťový výkon G = 98 160 000 TH/s, D = 443 bloků/den, I = 943 945 PRL/den, srovnatelné jednotky ověřené práce, nepřetržitou těžbu a N stále způsobilých peněženek. H = výkon poolu v TH/s, a = H/N průměrný výkon, h = výkon zkoumaného těžaře. Pool je zahrnut v G; při skutečně novém výkonu je nutné zvětšit jmenovatel. Cena 37 Kč/PRL, elektřina 5 Kč/kWh a spotřeba 100 W včetně příslušného podílu PC jsou ilustrativní předpoklady, nikoli ověřený kurz, tarif ani spotřeba konkrétní GPU. Běžný proporcionální pool s 1% poplatkem je srovnávací model.

    očekávané bloky za T dní = T * D * H / G
    šance alespoň na jeden blok ≈ 1 - exp(-očekávané bloky)
    očekávaná odměna celého poolu = T * I * H / G
    očekávaný rovný podíl = T * I/G * 0,825 * a
    očekávaný bonus nálezce = T * I/G * 0,10 * h
    očekávaná odměna PROP s 1% poplatkem = T * I/G * 0,99 * h
    hrubá očekávaná provize = T * I/G * 0,075 * H

Jde o stacionární aproximaci s Poissonovým počtem nálezů. Změny obtížnosti, emise, účasti, kvalifikace, výpadky a osiřelé bloky mění výsledek. Model počítá očekávané nároky, nikoliv výplatní termín. Zaokrouhlení v tabulkách slouží pouze prezentaci.

### 9.2 Připravovaná bonusová kampaň – NEAKTIVNÍ

Aktivní blokové odměny: 82,5 % rovný podíl, 10 % nálezce, 7,5 % pool. Níže uvedené bonusy jsou navržené samostatné pobídky, nikoliv aktuálně garantované platby nebo srážky z odměn těžařů.

| Celkový ověřený výkon FAIR PAY | Společný fond denně | Maximálně za 30 dní v pásmu |
|---|---:|---:|
| Pod 5 PH/s (5 000 TH/s) | 1 PRL | 30 PRL |
| Od 5 PH/s do méně než 50 PH/s | 3 PRL | 90 PRL |
| 50–100 PH/s včetně | 5 PRL | 150 PRL |
| Nad 100 PH/s | 10 PRL | 300 PRL |

Společný propagační fond je pod 5 000 TH/s (5 PH/s) 1 PRL denně a od 5 PH/s včetně 3 PRL denně. Rozhoduje ověřený průměr výkonu FAIR PAY za uzavřený den UTC, bez SOLO. Krátká špička nestačí a pokles neruší už získané odměny. Běžné blokové odměny ani samostatný výkonnostní bonus se nemění. Kampaň zůstává vypnutá do zajištění financování a ověřeného vypořádání.

Při 5 PH/s vychází za 30 dní očekávaná provize 108,18 PRL proti 90 PRL za fond při každodenní výplatě: očekávaná rezerva nad náklady na fond je 18,18 PRL před provozními náklady. Šance na alespoň jeden blok za 30 dní je asi 49,2 %, takže kampaň nemůže spoléhat na včasnou provizi.

Při 50 TH/s model za 30 dní čeká provizi 1,08 PRL proti 30 PRL za startovní fond: schodek 28,92 PRL před náklady. Provize v průměru pokryje 1 PRL denně přibližně od 1,39 PH/s, bez provozu a dalších pobídek. Z vyčleněných 56 PRL bez doplňování lze pokrýt 56 startovních dní nebo 18 celých dní po 3 PRL, před poplatky.

Společný fond je pro celý tým, ne pro každého. Od 50 PH/s včetně platí 5 PRL, při přesně 100 PH/s stále 5 PRL. Nejvyšší příslušné pásmo se nepřičítá k nižším. Při ilustrativním kurzu stojí měsíc 3 330 / 5 550 / 11 100 Kč. Podíl jednotlivce = denní fond / počet způsobilých účastníků, zaokrouhleno dolů v grains. Pokud nikdo nesplní podmínky, nic se nepřidělí; automatický převod zbytků do dalšího dne se nepředpokládá.

| Ověřený výkon účastníka | Individuální výkonnostní bonus denně | Maximálně za 30 dní |
|---|---:|---:|
| Do 80 TH/s včetně | 0 | 0 |
| Nad 80 až 500 TH/s včetně | 0,05 PRL | 1,5 PRL |
| Nad 500 TH/s | 0,1 PRL | 3 PRL |

Každá způsobilá peněženka s výkonem nad 500 TH/s získá při aktivní kampani a splnění jejích podmínek nejvyšší nominální bonus 0,1 PRL/den, bez horní hranice individuálního výkonu (například 501, 1 000 nebo 10 000 TH/s). Jde o strop výše bonusu, nikoli o omezení výkonu. Bonusy se nesčítají, strop je 0,1 PRL/den na účastníka. Výkonnostní bonus platí jen při souhrnném výkonu FAIR PAY do 500 PH/s včetně; nad tuto hranici se vypíná. Společný fond pokračuje podle svého pásma. Návrh: vyhodnotit ověřený průměr dokončeného UTC dne, přepočítávat pásma každý den i směrem dolů, zmrazit kvalifikaci a závazky za den. Způsob měření, ověření osob, minimální denní aktivita, financování a výplatní integrace ještě nejsou dokončené. Hodinová bloková kvalifikace neprokazuje celodenní těžbu. Automatické připisování ani výplaty kampaně nejsou zapnuté.

Před garantovaným bonusem je nutné vyčlenit skutečně dostupné potvrzené prostředky na celé slíbené období, poplatky i provozní rezervy. Pouze vlastní prostředky poolu nebo samostatně poskytnutý propagační fond, nikdy nároky těžařů ani nerozdělená rezerva blokových odměn. Případný finanční strop či poměrné krácení musí být předem zveřejněnou podmínkou, ne dodatečnou změnou již získaných nároků. Strop z dostupných provizí je návrh ochrany, nikoli schválené aktivní pravidlo. Před vyčerpáním prostředků ukončit nové závazky. Zajistit audit, jedinečné vypořádání dne, odolnost proti dvojímu započtení a ověření jedné osoby / jedné způsobilé peněženky.

### 9.3 Růst od 10 do 100 000 způsobilých peněženek

Homogenní model: každý těžař 15 TH/s, výkonnostní bonus nulový. Provize je výhradně příjem poolu, nikoliv jiné příjmy. Náklad společného fondu předpokládá jeho plné financování a aktivaci po celý měsíc.

| Způsobilé peněženky | Pool PH/s | Očekávané bloky / 30 dní | Šance ≥1 blok | Provize PRL | Společný fond PRL | Provize po fondu PRL |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 0,150 | 0,020 | 2,01% | 3,25 | 30 | -26,75 |
| 100 | 1,500 | 0,203 | 18,38% | 32,46 | 30 | 2,46 |
| 500 | 7,500 | 1,015 | 63,78% | 162,28 | 90 | 72,28 |
| 1 000 | 15,000 | 2,031 | 86,88% | 324,55 | 90 | 234,55 |
| 1 500 | 22,500 | 3,046 | 95,25% | 486,83 | 90 | 396,83 |
| 10 000 | 150,000 | 20,309 | >99.99% | 3 245,53 | 300 | 2 945,53 |
| 50 000 | 750,000 | 101,543 | >99.99% | 16 227,66 | 300 | 15 927,66 |
| 100 000 | 1 500,000 | 203,087 | >99.99% | 32 455,32 | 300 | 32 155,32 |

Jeden očekávaný blok za 30 dní vyžaduje asi 7,386 PH/s, ale znamená jen 63,2% šanci na alespoň jeden nález. Pro 95% šanci je potřeba asi 22,126 PH/s. Z referenčního průměrného bloku činí provize 159,81 PRL před náklady. Jeden takový skutečně nalezený a vypořádaný blok by pokryl měsíční fond 90 nebo 150 PRL, ale ne 300 PRL. Dva by pokryly 300 PRL před dalšími výdaji. Jde o model, nikoli jistotu. Při základním fondu 3 PRL/den se očekávané provize vyrovnají samotnému fondu přibližně u 4,160 PH/s, bez dalších nákladů.

Při stejném průměrném výkonu dvojnásobný počet těžařů znamená dvojnásobnou očekávanou frekvenci bloků, ale poloviční rovný podíl na blok. Dlouhodobý očekávaný rovný příjem jednotlivce zůstává stejný. Pouhý růst počtu lidí tedy nezvyšuje výnos jednotlivce. Podíl ze společného fixního fondu s počtem účastníků klesá.

### 9.4 Model 50 000 nepřetržitě způsobilých těžařů

Rovný podíl na jednom skutečném bloku = 82,5 % / 50 000 = 0,00165 % jeho odměny. Při referenčním průměru by to bylo 0,03515822 PRL (asi 1,30 Kč). Skutečnou částku určí konkrétní blok a celočíselný výpočet. Počet 50 000 je hypotetická adopce, ne aktuální stav ani prokázaná kapacita serveru.

| Průměr TH/s | Pool PH/s | Bloků/den | Bloků/30 dní | Provize PRL/30 dní |
| --- | ---: | ---: | ---: | ---: |
| 15 | 750 | 3,38 | 101,54 | 16 227,66 |
| 30 | 1 500 | 6,77 | 203,09 | 32 455,32 |
| 40 | 2 000 | 9,03 | 270,78 | 43 273,76 |
| 60 | 3 000 | 13,54 | 406,17 | 64 910,64 |
| 110 | 5 500 | 24,82 | 744,65 | 119 002,85 |

Očekávaná hrubá měsíční odměna jedné způsobilé peněženky v PRL včetně statistického bonusu nálezce, bez obou propagačních bonusů:

| Průměr TH/s | 15 TH/s | 30 TH/s | 60 TH/s |
| --- | ---: | ---: | ---: |
| 15 | 4,00 | n/a | n/a |
| 30 | 7,57 | 8,01 | 8,87 |
| 40 | 9,95 | 10,39 | 11,25 |
| 60 | 14,71 | 15,15 | 16,01 |
| 110 | 26,61 | 27,05 | 27,91 |

n/a = nemožná kombinace: při přesném průměru 15 TH/s a minimu 15 TH/s nemůže být některá peněženka nad 15 TH/s, pokud jsou všechny ostatní také způsobilé. Vyšší průměr musí skutečně dodat účastníci.

Při 50 000 způsobilých peněženkách je již minimální celkový výkon 750 PH/s. Individuální výkonnostní bonus se proto ve všech těchto scénářích VYPÍNÁ. Společný fond 10 PRL/den by přidal pouhých 0,006 PRL na peněženku za 30 dní, pokud bude aktivován a financován. Rozhodující je těžba, nikoli propagační fond.

### 9.5 FAIR PAY versus běžný pool: 50 000 těžařů, průměr 40 TH/s

Při 2 EH/s očekáváme 270,78 bloků za měsíc. Očekávaný rovný podíl je 9,5202 PRL měsíčně. Tabulka odděluje aktivní těžební pravidla a připravovanou kampaň. Příklad elektřiny: 100 W × 720 hodin × 5 Kč/kWh = 360 Kč za měsíc. Skutečná spotřeba závisí na zařízení a efektivitě.

| Výkon TH/s | Rovný podíl PRL | Oček. nálezce PRL | FAIR PAY PRL | Plán. bonus PRL | Celkem Kč s bonusem | PROP 1 % Kč | FAIR PAY po elektřině Kč |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 9,5202 | 0,4327 | 9,9530 | 0,006 | 368,48 | 158,51 | 8,48 |
| 30 | 9,5202 | 0,8655 | 10,3857 | 0,006 | 384,49 | 317,02 | 24,49 |
| 40 | 9,5202 | 1,1540 | 10,6742 | 0,006 | 395,17 | 422,70 | 35,17 |
| 60 | 9,5202 | 1,7310 | 11,2512 | 0,006 | 416,52 | 634,05 | 56,52 |
| 110 | 9,5202 | 3,1734 | 12,6936 | 0,006 | 469,89 | 1 162,42 | 109,89 |

Poslední sloupec zahrnuje hypotetický financovaný bonus a odečítá pouze elektřinu. Bez kampaně je třeba odečíst i její korunovou hodnotu. Pro 15 TH/s vychází očekávaný příjem včetně kampaně 368,48 Kč oproti 158,51 Kč na modelovém 1% poolu. Po elektřině činí přebytek jen 8,48 Kč, před opotřebením. Při očekávaném počtu bloků, avšak bez vlastního bonusu nálezce, činí výsledek -7,53 Kč. Vlastní měsíční šance na nalezení bloku je u 15 TH/s jen 0,203 %. Vzácný bonus proto nelze zaměňovat za běžný měsíční příjem; také počet bloků poolu kolísá. Minimum 0,5 PRL a zralost ovlivňují termín výplaty.

Bez kampaně je FAIR PAY výhodnější nebo shodný proti modelu s 1% poplatkem, když 0,825a + 0,10h ≥ 0,99h, tedy h ≤ (0,825/0,89)a. Při průměru 40 TH/s je hranice asi 37,08 TH/s. Nad ní model přináší vyšší hrubý očekávaný výnos na běžném poolu. Při shodném výkonu všech dostávají těžaři FAIR PAY 92,5 % hrubé proporcionální odměny, zatímco 1% pool 99 %. Nejde o nové peníze, ale přerozdělení. Silnější těžaři musí chtít dobrovolně spolupracovat; jejich příchod není jistý. Mezní cena elektřiny = hrubý příjem v Kč / spotřebované kWh. Rentabilita musí dále zahrnout hardware, chlazení, případné daně a další náklady.

### 9.6 Financování výkonnostního bonusu a stresový test

Při referenční výtěžnosti činí očekávaný příspěvek do 7,5% provize 0,000721229 PRL za 1 TH/s a den. Bonus 0,05 PRL si v průměru pokryje výkon přibližně 69,33 TH/s, bonus 0,1 PRL přibližně 138,65 TH/s. Druhá hranice je níže než skutečná kvalifikace nad 500 TH/s. Nejde o skutečně získaný příjem od jednotlivce, ale o jeho očekávaný příspěvek.

| Výkon TH/s | Provize PRL/den | Výkonnostní bonus PRL/den | Zůstává PRL/den |
| --- | ---: | ---: | ---: |
| 15 | 0,01082 | 0,00 | 0,01082 |
| 80 | 0,05770 | 0,00 | 0,05770 |
| 81 | 0,05842 | 0,05 | 0,00842 |
| 110 | 0,07934 | 0,05 | 0,02934 |
| 250 | 0,18031 | 0,05 | 0,13031 |
| 500 | 0,36061 | 0,05 | 0,31061 |
| 501 | 0,36134 | 0,10 | 0,26134 |
| 600 | 0,43274 | 0,10 | 0,33274 |
| 1 000 | 0,72123 | 0,10 | 0,62123 |

Tabulka platí do souhrnného limitu 500 PH/s a při plném financování. Provize musí pokrýt ještě společný fond a provoz. Stresové scénáře s identickým výkonem peněženek těsně pod nebo na 500 PH/s:

| TH/s na peněženku | Peněženek | Pool PH/s | Provize PRL/30 dní | Výkonnostní bonus PRL | Společný fond PRL | Přebytek PRL | Přebytek při −25 % výnosu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 33 333 | 499,995 | 10 818,33 | 0,00 | 300 | 10 518,33 | 7 813,75 |
| 81 | 6 172 | 499,932 | 10 816,97 | 9 258,00 | 300 | 1 258,97 | -1 445,27 |
| 85 | 5 882 | 499,970 | 10 817,79 | 8 823,00 | 300 | 1 694,79 | -1 009,66 |
| 110 | 4 545 | 499,950 | 10 817,36 | 6 817,50 | 300 | 3 699,86 | 995,52 |
| 600 | 833 | 499,800 | 10 814,11 | 2 499,00 | 300 | 8 015,11 | 5 311,58 |

Poslední sloupec počítá s poklesem očekávané výtěžnosti provize o 25 % na TH/s, například kvůli vyšší obtížnosti či nižší emisi, při nezměněných bonusových závazcích. Je vidět, že samotná hranice 500 PH/s a provize 7,5 % nezaručují udržitelnost. Společný fond v těchto scénářích stojí 300 PRL/měsíc. Skutečný rozpočet se musí řídit již zralými a dostupnými provizemi, rezervou, provozními výdaji a závazky, nikoliv předpokládaným budoucím nálezem. Náklady výkonnostních bonusů nelze odvodit jen z průměru výkonu: záleží na celé skladbě účastníků.

### 9.7 Zhodnocení a omezení

Při 50 000 peněženkách a průměru 40 TH/s činí teoretická hrubá provize 43 273,76 PRL za 30 dní. Po hypotetickém společném fondu 300 PRL zbývá 42 973,76 PRL před provozem, síťovými poplatky, rezervami a dalšími náklady; individuální bonus je v tomto měřítku vypnut. Nejde o čistý ani skutečně dosažený zisk. Předpokládaná adopce je rozsáhlá a neprokázaná; pobídky mění složení těžařů a potřebujeme samostatné zátěžové testy ověřování práce, sítě, databáze a výplat.

Pokud by celých 2 EH/s bylo skutečně novým výkonem sítě, použijeme G + 2 EH/s, což při neměnné emisi sníží odhady bloků i provize přibližně o 2 %. Vyšší nárůst konkurence, pokles emise nebo ceny PRL může mít mnohem větší dopad. Před finančním rozhodnutím je nutná aktualizace vstupů.

FAIR PAY může zvýhodnit menší těžaře v dostatečně výkonném dobrovolném kolektivu. Kampaň může pomoci získat účastníky, ale nesmí slibovat nefinancované bonusy. Neprokazujeme, že každý vydělá na elektřinu, že silnější těžaři přijdou nebo že pool najde minimální počet bloků. Oba propagační bonusy zůstávají neaktivní, dokud nebude schváleno a ověřeno jejich oddělené financování a vypořádání. Referenční model není výplatní systém.

## 10. DYNAMIC POOL FEE: veřejný závazek

### Veřejný příslib zakladatele

Já, FussyCraft, zakladatel projektu LAJKTO, se veřejně zavazuji, že z dlouhodobě udržitelného růstu LAJKTO FAIR PAY bude mít prospěch i jeho těžební komunita. Současná provize FAIR PAY ve výši 7,5 % slouží k financování vývoje, provozu, síťových poplatků za výplaty, financovaných bonusových programů a finanční stability poolu.

Jakmile skutečně získané a potvrzené příjmy z provizí v PRL dlouhodobě pokryjí provoz poolu i příslušné bonusové závazky, při dostatečné finanční rezervě a kladném provozním výsledku, začne LAJKTO postupně snižovat provizi FAIR PAY až na cílová **2 %**. Každé snížení provize vrátí odpovídající část skutečné blokové odměny do rovného podílu způsobilých těžařů. Bonus nálezce zůstane 10 %.

Rozhodnutí bude vycházet ze skutečných finančních výsledků, nikoli z hypotetického výkonu, předpokládaných bloků nebo dosud nezískaných výnosů. Komunita bude informována o výsledcích hodnocení, důvodech případného odkladu a každé schválené změně provize před jejím vstupem v platnost. Jde o veřejný závazek k podmíněnému a udržitelnému snižování provize, nikoli o slib konkrétního termínu nebo garantovaného těžebního výnosu.

**FussyCraft | Zakladatel LAJKTO | 30. listopadu 2026**

### Pravidlo finančního vyhodnocování

- Po každém dokončeném 30denním hodnoticím období vyhodnotit provozní výsledek FAIR PAY. Počítat pouze skutečně získané, zralé a dostupné příjmy poolu z provizí v PRL. Skutečné náklady v jiných měnách přepočítávat jednotným a zdokumentovaným způsobem; nezapočítávat nerealizovaný růst ceny PRL jako příjem.
- Před snížením pokrýt příslušné závazky společného fondu a výkonnostních bonusů, infrastrukturu, údržbu, síťové poplatky za výplaty, další provozní závazky a přiměřenou zdokumentovanou rezervu na kolísání nálezů. Test rentability musí zohlednit i plánované bonusy platné pro danou velikost poolu; jejich pouhé ponechání v neaktivním stavu není důkazem schopnosti je financovat. Nároky těžařů a nerozdělená rezerva blokových odměn nesmějí financovat tento závazek.
- Zahájit snižování při prvním hodnocení, kdy skutečné provize prokazatelně a udržitelně financují pool i příslušné bonusy, provozní výsledek je kladný a nejbližší nižší provize je finančně udržitelná za konzervativních předpokladů založených na pozorovaných výsledcích. Samotné externí financování rozjezdu není důkazem soběstačnosti.
- Snižovat postupně, standardně o 0,5 procentního bodu, případně o menší udržitelný krok, až k cílovým 2 %. Pokračovat v pravidelném hodnocení a snižování, dokud jsou splněny podmínky. Provize se nesmí skrytě zvyšovat; případná výjimečná budoucí změna vyžaduje samostatné veřejné zdůvodnění a oznámenou aktualizaci pravidel.
- Zveřejnit souhrn příjmů, nákladů, financování bonusů, stavu rezerv, rozhodnutí a data účinnosti, bez zveřejňování soukromých osobních či finančních údajů. Při nesplnění podmínek uvést důvod a vyhodnotit stav znovu. Žádné zpětné změny: rozhoduje politika platná při nalezení bloku.
- Každou skutečnou změnu provize samostatně verzovat, otestovat, oznámit a sjednotit v účetnictví, API a dokumentaci. Do prvního schváleného snížení platí 7,5 %. SOLO zůstává 0,25 %. Obě propagační kampaně jsou nadále neaktivní, dokud nebude zajištěno samostatné financování a ověřené vypořádání.

Při zachovaném 10% bonusu nálezce platí: rovný podíl = 90 % minus aktuální provize poolu.

| Fáze (ilustrativní) | Rovný podíl | Nálezce | Provize poolu |
|---|---:|---:|---:|
| Současná aktivní pravidla | 82,5 % | 10 % | 7,5 % |
| Příklad mezikroku | 83 % | 10 % | 7 % |
| Příklad mezikroku | 85 % | 10 % | 5 % |
| Příklad mezikroku | 87 % | 10 % | 3 % |
| Cílová pravidla | 88 % | 10 % | 2 % |

Mezikroky ukazují směr, nikoli časový harmonogram. Při cílové provizi připadne do rovného podílu o 5,5 procentního bodu více z každé skutečné blokové odměny než dnes. Dosavadní ekonomické tabulky whitepaperu používají současnou aktivní provizi, nikoli budoucí 2 %.

## 11. FRIDAY COMMUNITY BONUS: veřejný závazek

### Veřejný příslib zakladatele

Já, FussyCraft, zakladatel projektu LAJKTO, se veřejně zavazuji, že každý pátek vrátíme **10 % kladného, skutečně dosaženého čistého týdenního provozního přebytku LAJKTO FAIR PAY** jeho aktivním kvalifikovaným těžařům.

Čím více PRL poolu zbude po odečtení všech oprávněných provozních nákladů a dalších příslušných závazků, tím více vrátíme aktivní těžební komunitě. Jde o samostatnou odměnu nad rámec běžných blokových odměn, bonusu nálezce, připravovaného společného denního fondu a výkonnostních bonusů. Závazek platí i při postupném snižování provize poolu k cílovým 2 %.

**FussyCraft | Zakladatel LAJKTO | 30. listopadu 2026**

### Pravidlo vypořádání

- Započítat pouze skutečně získané, zralé a dostupné příjmy FAIR PAY z provozních provizí za uzavřené týdenní období. Odečíst zdokumentované provozní náklady, síťové poplatky za výplaty, příslušné bonusové závazky, další závazky a nezbytné doplnění rezerv. Před vyhlášením rozdělitelného přebytku zohlednit předchozí ztráty a nekryté závazky. Nepočítat očekávané budoucí bloky, nároky těžařů, nerozdělenou rezervu blokových odměn, vklady ani nerealizovaný růst ceny PRL. Příjmy ani výdaje nezapočítávat dvakrát.
- Z kladného čistého přebytku vyčlenit 10 % pro páteční komunitní bonus. Pokud je výsledek nulový nebo záporný, nový bonus nevzniká. Zbývajících 90 % přebytku zůstává poolu. Výpočet v celých grains, zaokrouhlení dolů.
- Bonus se dělí rovným dílem **výhradně mezi aktivní kvalifikované těžaře FAIR PAY**, jedna způsobilá peněženka na ověřeného účastníka, bez rozdílu výkonu nad kvalifikační hranicí. Historické neaktivní peněženky, těžaři výhradně v režimu SOLO a duplicitní identity nemají nárok. Platí běžná kvalifikace FAIR PAY: nejméně 15 TH/s a 60 minut doložené aktivní těžby. Návrh doplňující týdenní kvalifikace: ověřená práce v uzavřeném týdnu a aktivní kvalifikace při páteční uzávěrce. Přesná implementace časové podmínky a ověření osob musí být dokončena a zveřejněna před aktivací.
- Navržené účetní období: od pátku 00:00 UTC do následujícího pátku 00:00 UTC, vyhodnocení uzavřeného týdne a oznámení přídělu v pátek. Každý týden vypořádat jen jednou s neměnným záznamem kvalifikace. Pokud nikdo nesplní podmínky, vypočtený komunitní příděl odděleně vyhradit pro pozdější způsobilé vypořádání; nepřevádět ho do příjmů poolu ani nezapočítat podruhé. Zaokrouhlovací zbytky zůstanou vyhrazené komunitě.
- Zveřejnit týdenní souhrn skutečných provizí, zdokumentovaných odpočtů, čistého přebytku, 10% komunitní odměny, počtu způsobilých peněženek a stavu vypořádání, bez soukromých osobních údajů. Rozlišovat páteční připsání nároku a potvrzenou platbu na blockchainu. Při stávajícím minimu výplaty 0,5 PRL se mohou menší nároky kumulovat do dosažení výplatní hranice podle schválené integrace.
- Týdenní komunitní bonus zahrnout rovněž do měsíčního posouzení udržitelnosti DYNAMIC POOL FEE. Snižování provize nesmí předpokládat, že tento závazek neexistuje.

Je-li S čistý týdenní přebytek v grains a N počet způsobilých účastníků:

    W = floor(max(0, S) / 10)
    podíl = floor(W / N), pokud N > 0, jinak 0
    zůstatek poolu = max(0, S) - W

W je komunitní fond před zaokrouhlením jednotlivých přídělů; nerozdělená část zůstane vyhrazená komunitě. Příklady představují čisté příjmy poolu po odpočtech, **nikoliv smyšlené blokové odměny**.

| Čistý přebytek za týden | Komunitní bonus (10 %) | Zbývá poolu (90 %) |
|---:|---:|---:|
| 0 PRL | 0 PRL | 0 PRL |
| 100 PRL | 10 PRL | 90 PRL |
| 200 PRL | 20 PRL | 180 PRL |
| 1 000 PRL | 100 PRL | 900 PRL |

Příklad: při čistém přebytku 200 PRL a 100 aktivních kvalifikovaných těžařích připadne komunitě 20 PRL, tedy 0,2 PRL každé způsobilé peněžence před zaokrouhlením. Jde o vysvětlení pravidla, nikoli odhad týdenního zisku.

**Stav:** Veřejný závazek zveřejněn. Výpočet týdenního bonusu, ověření účastníků, oddělené účetnictví, audit a výplatní integrace zatím nejsou nasazeny. Automatické páteční připsání ani platby nejsou prohlašovány za aktivní. Stávající bloková politika se nemění. Dřívější ekonomické tabulky v kapitole 9 vyjadřují zůstatky před tímto novým týdenním přerozdělením a dalšími náklady, nikoli konečný zisk poolu.

## 12. Závěr

FAIR PAY je jiný způsob rozdělení skutečné odměny, nikoliv univerzální náhrada PROP nebo PPS. Nezvyšuje celkovou odměnu poolu matematickým trikem. O jeho úspěchu rozhodne dlouhodobá dobrovolná účast, důvěryhodné ověření práce, ekonomická udržitelnost a skutečné výsledky. Věcná kritika je vítána.

**LAJKTO FAIR PAY | V jednotě je síla.**
