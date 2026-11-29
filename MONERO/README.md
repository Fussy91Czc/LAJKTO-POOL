# MONERO (XMR) mining pool

**Algorithm:** RandomX · **Operator:** LAJKTO POOL  
[PPLNS dashboard](https://lajkto.eu/pool/xmr.php) · [SOLO dashboard](https://lajkto.eu/pool/xmr.php?mode=solo) · [API reference](API.md)

| Mode | Stratum URL | Fee | Minimum payout | HiveOS |
|---|---|---:|---:|---|
| PPLNS | `stratum+tcp://lajkto.eu:4444` | 3% | 0.01 XMR | [JSON](https://lajkto.eu/pool/hiveos/lajkto-xmr-pplns.json) |
| SOLO | `stratum+tcp://lajkto.eu:4445` | 2% | 0.01 XMR | [JSON](https://lajkto.eu/pool/hiveos/lajkto-xmr-solo.json) |

Use a valid XMR receiving address and RandomX-compatible mining software. PPLNS and SOLO have independent mining modes.

## Statistics and history

- [PPLNS statistics JSON](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=pool)
- [SOLO statistics JSON](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=solo)
- [Node/backend status](https://lajkto.eu/pool/xmr-api.php)
- [PPLNS block data](https://lajkto.eu/pool/xmr-data.php?type=blocks&mode=pool&limit=5) · [SOLO block data](https://lajkto.eu/pool/xmr-data.php?type=blocks&mode=solo&limit=5)
- Dashboard shows hashrate history, block statistics, payout history, wallet lookup and miner performance.

Server-side listing services can request the public mode-specific JSON. There is not yet a dedicated combined directory endpoint with verified CORS for XMR.

[API reference](API.md) · [All pools](../README.md)
