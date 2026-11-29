# LKCT public statistics API

**Listing endpoint:** [https://lajkto.eu/pool/lkct-stats.php](https://lajkto.eu/pool/lkct-stats.php)

Verified HTTP 200, JSON, CORS `*`. No authentication for GET. Recommended polling: at least 30 seconds. Backend failures must be treated as unavailable.

| JSON field | Meaning |
|---|---|
| coin | LKCT |
| pool.hashrate | LAJKTO PPLNS + SOLO hashrate in H/s |
| pool.miners | Sum of mode-reported connected miners |
| pool.fee_percent | PPLNS fee; not the SOLO fee |
| pool.min_payout | Minimum payout in LKCT |
| pool.payout_scheme | PPLNS + SOLO |
| pool.stratum_endpoints | PPLNS, PPLNS mobile and SOLO connection information |
| pool_modes.pplns | PPLNS hashrate and miners |
| pool_modes.solo | SOLO hashrate and miners |
| external_pools | Separately tracked third-party pool data, where available |
| tracked_pool_totals | Sum across known reporting pools; not network-wide unique miners |
| network | Optional network metrics; network miner field is scoped to tracked pools |
| updated_at | UTC time of response assembly |

For mode-specific fee, payout, hashrate, blocks and additional dashboard fields use:

- [PPLNS JSON](https://lajkto.eu/pool/lkct-live.php?mode=pool)
- [SOLO JSON](https://lajkto.eu/pool/lkct-live.php?mode=solo)

Read the `selected` object for the requested mode: `hashrate_hs`, `connected_miners`, `fee_percent`, `minimum_payout`, `total_blocks`, `total_paid` and other available metrics. These dashboard responses may include individual miner-related data; external integrations must extract only aggregate fields. No CORS header was observed for dashboard JSON. The listing endpoint is the preferred integration.

```bash
curl -fsS https://lajkto.eu/pool/lkct-stats.php
```

[Pool guide](README.md) · [All APIs](../API.md)
