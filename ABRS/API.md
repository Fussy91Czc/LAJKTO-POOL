# LAJKTO POOL – Aurora Borealis Coin (ABRS) Public API

**API version:** 1.0.0 · **Published:** 2026-11-29  
**Operator:** LAJKTO POOL · [Pool website](https://lajkto.eu/pool/)  
**Live JSON:** [https://lajkto.eu/pool/abrs-stats.php](https://lajkto.eu/pool/abrs-stats.php)

This public, lightweight, read-only endpoint is intended for ABRS Market, mining directories and monitoring integrations. No API key, account or wallet address is required. It reports LAJKTO's own ABRS pool, not the combined statistics of other operators.

## Request

~~~bash
curl -fsS https://lajkto.eu/pool/abrs-stats.php
~~~

~~~javascript
const response = await fetch("https://lajkto.eu/pool/abrs-stats.php");
if (!response.ok) throw new Error("ABRS statistics unavailable");
const stats = await response.json();
console.log(stats.pool.hashrate, stats.pool.miners, stats.pool_modes);
~~~

- GET returns HTTP 200 and JSON on success.
- HEAD returns headers without a body.
- OPTIONS returns HTTP 204 with CORS headers.
- Other methods return HTTP 405. A failed or invalid required backend response returns HTTP 503; do not treat an error as zero mining activity.
- CORS: Access-Control-Allow-Origin: * (no credentials).
- Recommended polling interval: 30 seconds or longer. Do not query on each page view if a server-side cache can be shared. The current web server may send no-store headers.
- All hashrates are in H/s. Divide by 1,000,000 to display MH/s. Fees are percentages, amounts are ABRS, and updated_at is UTC ISO 8601 (time this response was assembled, not a blockchain timestamp).

## Integration fields

| JSON path | Meaning |
|---|---|
| schema_version | API schema version |
| coin | ABRS |
| coin_name | Aurora Borealis Coin |
| algorithm | KAWPOW |
| operator, website | Pool identity and homepage |
| hashrate_unit | H/s |
| pool.hashrate | Sum of reported live hashrates for local PROP and SOLO modes |
| pool.effective_hashrate | Sum of reported effective hashrates |
| pool.miners | Sum of online miner counts; not deduplicated across modes |
| pool.workers | Sum of online worker counts |
| pool.miners_scope | Explanation of miner count scope |
| pool.payout_scheme | PROP + SOLO |
| pool.fee_percent | PROP fee only; see pool_modes for the individual fees |
| pool.fee_percent_scope | Explanation of top-level fee |
| pool.min_payout | PROP minimum payout in ABRS; see pool_modes for individual thresholds |
| pool.stratum_endpoints | Public mining connection addresses by mode |
| pool_modes.prop | PROP mode metrics |
| pool_modes.solo | SOLO mode metrics |
| network | Network metrics from ABRS backend, or null if unavailable |
| network.hashrate | Network hashrate in H/s |
| network.height | Latest height reported by backend |
| network.difficulty | Network difficulty |
| network.miners | null: network-wide miner count is not measured |
| updated_at | UTC time of response assembly |
| refresh_seconds | Recommended refresh interval (30 seconds) |

Each entry under pool_modes includes:

| Field | Meaning |
|---|---|
| payout_scheme | PROP or SOLO |
| hashrate | Live reported hashrate, H/s |
| effective_hashrate | Effective reported hashrate, H/s |
| miners | Online miners reported for this mode |
| workers | Online workers reported for this mode |
| fee_percent | Pool fee as a percentage |
| min_payout | Minimum payout, ABRS |
| stratum | Public Stratum address |
| blocks_found | Total blocks reported by this mode's backend |
| blocks.pending | Pending blocks |
| blocks.confirmed | Confirmed blocks |
| blocks.orphaned | Orphaned blocks |
| total_paid_abrs | Historical ABRS paid by this mode |
| sample_interval_seconds | Backend sample interval |
| live_window_seconds | Live hashrate estimation window |

## Mining modes

Configuration verified on publication; obtain current fees and minimums from the API rather than hard-coding them.

| Mode | Stratum | Fee | Minimum payout |
|---|---|---:|---:|
| PROP | stratum+tcp://lajkto.eu:3333 | 3% | 10 ABRS |
| SOLO | stratum+tcp://lajkto.eu:3334 | 2% | 10 ABRS |

## Data handling

The endpoint exposes aggregate statistics only. No individual miner wallets, worker names, payment transaction IDs, IP addresses, wallet keys, private RPC access or administrative functions are included. Network-wide miner totals are intentionally not invented. The same miner may be present in both modes. Block statistics are per mode as reported by the backend; the endpoint does not supply individual block records. A successful response is not a guarantee of current Stratum connectivity or future payouts.

## Česky

Veřejné API LAJKTO POOL pro ABRS poskytuje živé agregované statistiky režimů PROP a SOLO, včetně výkonu (H/s), aktivních těžařů, workerů, poplatků, bloků, výplat a informací o síti. Bez přihlášení a bez identifikátorů jednotlivých těžařů. Doporučený interval dotazů je 30 sekund nebo více. Počty těžařů v souhrnu nejsou deduplikované mezi režimy. Při chybě HTTP 503 zobrazte nedostupnost, nikoliv nulový výkon.

## Deutsch

Die öffentliche LAJKTO-POOL-API für ABRS liefert aggregierte Live-Statistiken für PROP und SOLO: Hashrate (H/s), aktive Miner und Worker, Gebühren, Blöcke, Auszahlungen und Netzwerkdaten. Kein API-Schlüssel erforderlich; keine individuellen Miner-Kennungen. Empfohlenes Abfrageintervall: mindestens 30 Sekunden. Miner-Zahlen sind zwischen den Modi nicht dedupliziert. HTTP 503 bedeutet nicht verfügbar, nicht null Hashrate.

**LAJKTO POOL** · [Website](https://lajkto.eu/pool/)


[ABRS pool guide](README.md) · [LAJKTO POOL directory](../README.md)
