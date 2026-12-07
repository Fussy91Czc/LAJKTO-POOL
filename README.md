# LAJKTO POOL

Official public mining-pool documentation, connection profiles and integration directory for **LAJKTO POOL**.

**Pool website:** [lajkto.eu/pool](https://lajkto.eu/pool/)  
**Machine-readable directory:** [pools.json](pools.json)  
**Integration guide:** [API.md](API.md)  
**Documentation release:** 1.0.0 · Verified 2026-11-29

This repository is dedicated to mining-pool operations and public statistics. It is not a coin source-code repository. Coin consensus code, wallet releases, token economics and private infrastructure are out of scope.

## Software LAJKTO · katalog v této větvi

**[Wallet](Wallet/README.md)** — PRL, BTC, LKCT, CATH a další peněženky.  
**[Miner](Miner/README.md)** — vlastní těžební nástroje LAJKTO.

## Supported pools

| Pool | Mining algorithm | Mining modes and fees | Minimum payout | Public API |
|---|---|---|---|---|
| [ABRS](ABRS/README.md) | KAWPOW | PROP 3%; SOLO 2% | 10 ABRS | [Directory JSON](https://lajkto.eu/pool/abrs-stats.php) |
| [LKCT](LKCT/README.md) | RandomX | PPLNS 3%; SOLO 2% | 20 LKCT | [Directory JSON](https://lajkto.eu/pool/lkct-stats.php) |
| [MONERO (XMR)](MONERO/README.md) | RandomX | PPLNS 3%; SOLO 2% | 0.01 XMR | [PPLNS JSON](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=pool) · [SOLO JSON](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=solo) |
| [CATH](CATH/README.md) | SHA-256d, Scrypt, RandomX | POOL 1%; SOLO 2% | 20 CATH | [POOL JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=pool) · [SOLO JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=solo) |
| [PRL (Pearl)](PRL/README.md) | Pearl mining | FAIR PAY 7.5%; SOLO 0.25% | FAIR PAY 0.5 PRL; SOLO direct coinbase | [FAIR PAY JSON](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) · [SOLO JSON](https://lajkto.eu/pool/prl/api.php?mode=solo&lang=en) |

Fees and thresholds are a verified configuration snapshot, not a promise that they never change. Read live API values where available.

## Stratum connections

All hosts below are `lajkto.eu`. Use the matching algorithm and mining mode.

| Pool | Shared mining port(s) | SOLO port(s) |
|---|---|---|
| ABRS | 3333 | 3334 |
| LKCT | 4450; 4452 (mobile PPLNS) | 4451 |
| MONERO | 4444 | 4445 |
| CATH | 43433 (SHA-256d), 43434 (Scrypt), 43435 (RandomX) | Same algorithm ports, SOLO mode selected by miner password |
| PRL | 34100 (FAIR PAY) | 34110 |

CATH testnet uses separate ports 43333–43335. Never mix testnet and mainnet. For miner connection profiles, mode selection and limitations, read each pool's documentation.

## Listing and monitoring integrations

ABRS and LKCT have dedicated aggregate JSON endpoints with CORS enabled. MONERO, CATH and PRL currently expose dashboard JSON APIs; their links are documented for server-side integrations, not as a guaranteed stable normalized listing contract. See [API.md](API.md) for precise differences, fields and recommended polling.

- Public pool dashboard links, mining modes, fees and minimums.
- Public block, payout and hashrate information where supported.
- Official HiveOS import links for ABRS, LKCT, MONERO and PRL.
- Public API discovery manifest, with each coin in its own directory.
- No miner credentials, wallet keys, private RPC access, private configuration, or server secrets.

## Česky

Tento repozitář slouží výhradně projektu LAJKTO POOL. Dokumentace je rozdělena podle podporovaných měn, včetně režimů těžby, poplatků, minimálních výplat, Stratum připojení, veřejných statistik a API pro katalogy. Neobsahuje zdrojové kódy jednotlivých kryptoměn. Aktuální hodnoty získávejte ze skutečného API; nedostupnost není nula.

## Deutsch

Dieses Repository dient ausschließlich LAJKTO POOL. Die Dokumentation ist nach Mining-Pools gegliedert und umfasst Mining-Modi, Gebühren, Mindestauszahlungen, Stratum-Verbindungen und öffentliche Statistik-APIs. Es enthält keinen Quellcode einzelner Kryptowährungen. Aktuelle Werte sind aus den Live-APIs zu lesen; Nichtverfügbarkeit bedeutet nicht null.

**LAJKTO POOL · Unity is strength.**
