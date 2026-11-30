# LAJKTO FAIR PAY: Technický a ekonomický whitepaper

**Verze dokumentu:** 1.0.1 · **Datum:** 30. 11. 2026  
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

## 9. Závěr

FAIR PAY je jiný způsob rozdělení skutečné odměny, nikoliv univerzální náhrada PROP nebo PPS. Nezvyšuje celkovou odměnu poolu matematickým trikem. O jeho úspěchu rozhodne dlouhodobá dobrovolná účast, důvěryhodné ověření práce, ekonomická udržitelnost a skutečné výsledky. Věcná kritika je vítána.

**LAJKTO FAIR PAY | V jednotě je síla.**
