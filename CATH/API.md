# CATH public mining-pool statistics

- [POOL JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=pool&lang=en)
- [SOLO JSON](https://lajkto.eu/pool/cath.php?data=stats&mode=solo&lang=en)

The dashboard endpoints returned HTTP 200 JSON; no CORS header was observed. They are intended for the dashboard, not a guaranteed normalized third-party schema. Use server-side access and the English locale; do not assume formatted strings are raw numerical values.

Top-level fields observed: `network`, `end`, `snapshot`, `windows`, `series`, `peak`, `noHistory`, `partial`, `online`, `status`, `unavailable`, `source`, `stamp`, `stats`, `ledger`.

The `stats` and `series` objects are organized into `sha256d`, `scrypt`, and `randomx`. Observed stats include display-formatted hashrate and miner count for each algorithm. The source also exposes historical windows (15 minutes, 1 hour, 6 hours, 1 day, 7 days, 30 days, 180 days and 365 days). Use the source's availability and freshness indicators. The ledger is not a documented aggregate JSON block-count contract; do not expose its rendered individual records to catalog users.

**Important:** Different proof-of-work algorithms cannot be meaningfully combined into one hashrate figure. Publish separate rows for SHA-256d, Scrypt and RandomX. If normalized numeric metrics are needed, a dedicated future listing schema should be introduced rather than guessing values from presentation strings.

[Pool guide](README.md) · [All APIs](../API.md)
