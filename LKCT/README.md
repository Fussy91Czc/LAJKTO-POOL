# LKCT mining pool

**Algorithm:** RandomX · **Operator:** LAJKTO POOL  
[PPLNS dashboard](https://lajkto.eu/pool/lkct.php) · [SOLO dashboard](https://lajkto.eu/pool/lkct.php?mode=solo) · [API reference](API.md)

## Connections and rewards

| Mode | Stratum URL | Fee | Minimum payout | HiveOS |
|---|---|---:|---:|---|
| PPLNS | `stratum+tcp://lajkto.eu:4450` | 3% | 20 LKCT | [JSON](https://lajkto.eu/pool/hiveos/lajkto-lkct-pplns.json) |
| PPLNS mobile | `stratum+tcp://lajkto.eu:4452` | 3% | 20 LKCT | Use mobile-compatible RandomX miner |
| SOLO | `stratum+tcp://lajkto.eu:4451` | 2% | 20 LKCT | [JSON](https://lajkto.eu/pool/hiveos/lajkto-lkct-solo.json) |

PPLNS mobile is an additional connection endpoint for the PPLNS mode, not a third independent reward pool. Use a valid LKCT receiving address. PPLNS distributes rewards under the pool's share-window policy; SOLO rewards the finder after the fee.

## APIs and dashboard features

- **Listing / MiningBoard:** [lkct-stats.php](https://lajkto.eu/pool/lkct-stats.php), public JSON, CORS enabled.
- [PPLNS dashboard JSON](https://lajkto.eu/pool/lkct-live.php?mode=pool) · [SOLO dashboard JSON](https://lajkto.eu/pool/lkct-live.php?mode=solo).
- [Block ledger](https://lajkto.eu/pool/lkct-blocks.php).
- Live and average hashrate, connected miners, effort, block and payment history, wallet lookup and performance graphs through the dashboard.
- Existing LKCT directory integration also reports external tracked pools separately. Never add those figures to LAJKTO's own pool statistics.

See [API reference](API.md). This page documents only the mining service, not LKCT blockchain or wallet development.

[All pools](../README.md)
