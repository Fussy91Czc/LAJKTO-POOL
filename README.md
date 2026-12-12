# LAJKTO POOL

Official public mining-pool documentation, connection profiles and integration directory for **LAJKTO POOL**.

**Pool website:** [lajkto.eu/pool](https://lajkto.eu/pool/)  
**Machine-readable directory:** [pools.json](pools.json)  
**Integration guide:** [API.md](API.md)  
**Documentation status:** mainnet operator directory · reviewed 2026-12-12. Verify fee and payout terms against each live service before connecting.

This repository is dedicated to mining-pool operations and public statistics. It is not a coin source-code repository. Coin consensus code, wallet releases, token economics and private infrastructure are out of scope.

## Supported pools

| Pool | Mining algorithm | Mining modes and fees | Minimum payout | Public API |
|---|---|---|---|---|
| [ABRS](ABRS/README.md) | KAWPOW | PROP 3%; SOLO 2% | 10 ABRS | [Directory JSON](https://lajkto.eu/pool/abrs-stats.php) |
| [LKCT](LKCT/README.md) | RandomX | PPLNS 3%; SOLO 2% | 20 LKCT | [Directory JSON](https://lajkto.eu/pool/lkct-stats.php) |
| [CATH](CATH/README.md) | SHA-256d, Scrypt, RandomX | POOL 1%; SOLO 2% | **100 CATH on LAJKTO** | [POOL JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=pool) · [SOLO JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=solo) |
| [PRL (Pearl)](PRL/README.md) | Pearl mining | FAIR PAY 7.5%; SOLO 0.25% | FAIR PAY 0.5 PRL; SOLO direct coinbase | [FAIR PAY JSON](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) · [SOLO JSON](https://lajkto.eu/pool/prl/api.php?mode=solo&lang=en) |

**Current network security:** LKCT protocol v17 and post-quantum consensus rules are active from mainnet block **100,000**; CATH post-quantum consensus rules are active from mainnet block **4,657**. Wallet-level protection may require migration of existing funds. [Official network and migration status](https://lajkto.eu/postquantum/).

**Retired service:** the former LAJKTO XMR pool is no longer available. Its dashboard redirects and its JSON endpoints return **HTTP 410 Gone**. Historical documentation remains in [MONERO](MONERO/README.md), but XMR must not be advertised as an active LAJKTO pool.

Additional published pool interfaces include [Deutsche e-Mark (DEM)](https://lajkto.eu/pool/dem.php) and [HRC](https://lajkto.eu/pool/hrc.php). Consult their live pages for currently supported modes and terms; they are not yet represented by the versioned directory manifest.

Fees and thresholds are a configuration snapshot, not a promise that they never change. Read live API values where available.

## Stratum connections

All hosts below are `lajkto.eu`. Use the matching algorithm and mining mode.

| Pool | Shared mining port(s) | SOLO port(s) |
|---|---|---|
| ABRS | 3333 | 3334 |
| LKCT | 4450; 4452 (mobile PPLNS) | 4451 |
| CATH | 43433 (SHA-256d), 43434 (Scrypt), 43435 (RandomX) | Same algorithm ports, SOLO mode selected by miner password |
| PRL | 34100 (FAIR PAY) | 34110 |

CATH public mainnet ports are **43433 (SHA-256d)**, **43434 (Scrypt)** and **43435 (RandomX)**. Operator-only test networks, if used, must be kept separate. For miner connection profiles, mode selection and limitations, read each pool's documentation.

## Listing and monitoring integrations

ABRS and LKCT have dedicated aggregate JSON endpoints with CORS enabled. CATH and PRL currently expose dashboard JSON APIs; their links are documented for server-side integrations, not as a guaranteed stable normalized listing contract. See [API.md](API.md) for precise differences, fields and recommended polling.

- Public pool dashboard links, mining modes, fees and minimums.
- Public block, payout and hashrate information where supported.
- Official HiveOS import links for ABRS, LKCT and PRL.
- Public API discovery manifest, with each coin in its own directory.
- No miner credentials, wallet keys, private RPC access, private configuration, or server secrets.

## Česky

Tento repozitář slouží výhradně projektu LAJKTO POOL. Dokumentace je rozdělena podle podporovaných měn, včetně režimů těžby, poplatků, minimálních výplat, Stratum připojení, veřejných statistik a API pro katalogy. Neobsahuje zdrojové kódy jednotlivých kryptoměn. Aktuální hodnoty získávejte ze skutečného API; nedostupnost není nula.

## Deutsch

Dieses Repository dient ausschließlich LAJKTO POOL. Die Dokumentation ist nach Mining-Pools gegliedert und umfasst Mining-Modi, Gebühren, Mindestauszahlungen, Stratum-Verbindungen und öffentliche Statistik-APIs. Es enthält keinen Quellcode einzelner Kryptowährungen. Aktuelle Werte sind aus den Live-APIs zu lesen; Nichtverfügbarkeit bedeutet nicht null.

**LAJKTO POOL · Unity is strength.**
