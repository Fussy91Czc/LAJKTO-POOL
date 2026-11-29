# ABRS mining pool

**Algorithm:** KAWPOW · **Operator:** LAJKTO POOL  
[PROP dashboard](https://lajkto.eu/pool/) · [SOLO dashboard](https://lajkto.eu/pool/solo.php) · [API reference](API.md)

## Connections and rewards

| Mode | Stratum URL | Fee | Minimum payout | HiveOS |
|---|---|---:|---:|---|
| PROP | `stratum+tcp://lajkto.eu:3333` | 3% | 10 ABRS | [JSON](https://lajkto.eu/pool/hiveos/lajkto-abrs-prop.json) |
| SOLO | `stratum+tcp://lajkto.eu:3334` | 2% | 10 ABRS | [JSON](https://lajkto.eu/pool/hiveos/lajkto-abrs-solo.json) |

Use a valid ABRS receiving address in the miner configuration. PROP distributes rewards proportionally to accepted work; SOLO rewards the block finder after fees. Actual payment eligibility follows pool rules.

## Public APIs and tools

- **Listing / ABRS Market:** [abrs-stats.php](https://lajkto.eu/pool/abrs-stats.php) – one aggregate JSON response for both modes, CORS enabled; 30-second recommended refresh.
- [PROP stats](https://lajkto.eu/pool/api.php?coin=abrs&type=pool) · [SOLO stats](https://lajkto.eu/pool/api.php?coin=abrs&type=solo).
- [Miners](https://lajkto.eu/pool/api.php?coin=abrs&type=miners).
- [Block API](https://lajkto.eu/pool/api.php?coin=abrs&type=blocks&limit=5) · [block ledger](https://lajkto.eu/pool/blocks.php).
- [Payout history](https://lajkto.eu/pool/payouts.php).
- [One-hour hashrate history](https://lajkto.eu/pool/api.php?coin=abrs&type=pool_history&period=3600).
- Wallet lookup and individual miner performance are available in the pool dashboard. For external directories use the dedicated aggregate endpoint, not identifiable miner records.

The listing endpoint includes both live and effective hashrates, online miners/workers, fees, payout threshold, block counts, paid amounts and network information. Block records are separate; the aggregate endpoint intentionally contains no miner identifiers. The legacy block list is not a combined mode-classified block list.

[API schema and examples](API.md) · [All pools](../README.md)
