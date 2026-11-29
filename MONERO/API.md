# MONERO public pool API

Public JSON, HTTP GET, no authentication observed:

- PPLNS: [xmr-data.php?type=pool&mode=pool](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=pool)
- SOLO: [xmr-data.php?type=pool&mode=solo](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=solo)

Both returned HTTP 200 on 2026-11-29. No CORS header was observed; use server-side requests and poll at least 30 seconds apart. No dedicated normalized listing endpoint is published yet.

| Field | Meaning |
|---|---|
| mode | pool or solo |
| scheme | PPLNS or SOLO |
| pool_fee_percent | Fee as a percentage |
| minimum_payout_xmr | Minimum payment in XMR |
| live_hashrate_hs | Live reported rate in H/s |
| effective_hashrate_hs | Effective reported rate in H/s |
| online_miners | Online miners reported for the selected mode |
| blocks_found | Reported total found |
| blocks.pending / confirmed / orphaned | Block counters |
| total_paid_xmr | Reported cumulative payouts |
| network.height / hashrate_hs / difficulty | Network metrics |

For aggregate LAJKTO figures, request both modes and sum their hashrates only when both values are present and fresh; online miner counts are not deduplicated. A nonzero estimated hashrate can coexist with zero online miners because the metrics use different observation windows. Do not fabricate a worker count.

The dashboard also requests `type=blocks`, `type=payments`, `type=miners`, and wallet-specific `type=miner` from xmr-data.php. Its public block queries were checked. Wallet-specific and payment endpoints are dashboard features rather than recommended catalog inputs.

[Pool guide](README.md) · [All APIs](../API.md)
