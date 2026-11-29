# PRL public pool API

[FAIR PAY JSON](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) · [SOLO JSON](https://lajkto.eu/pool/prl/api.php?mode=solo&lang=en)

Verified HTTP 200 JSON without authentication. No CORS header was observed. Use a server-side adapter. The dashboard API returns both mode summaries. Its `version` field was observed as 0.6; this is not the reward-policy version. Policy rates were verified separately in the live payload.

| JSON path | Meaning |
|---|---|
| fairpay.ready / solo.ready | Readiness reported by the backend |
| fairpay.port / solo.port | Mining port |
| fairpay.fee_bps / solo.fee_bps | Fee in basis points (500 / 25) |
| fairpay.wallets / solo.wallets | Mode-reported wallet count |
| fairpay.workers / solo.workers | Worker count |
| fairpay.hashrate / solo.hashrate | Native string-valued hashrate metric; confirm unit before conversion |
| fairpay.blocks / solo.blocks | Mode-reported block count |
| fairpay.paid_grains / solo.paid_grains | Native integer-string payout amount |
| mining_active / payouts_active | Backend service flags |
| statistics_current / statistics_updated_at | Freshness indicator and source timestamp |
| ledger_available / rate_calibrated | Data availability and calibration flags |
| metrics | Metrics for the requested mode |
| blocks / payouts | Dashboard records; not recommended as raw public directory inputs |

Do not treat a stale/unready mode as zero hashrate or use a numeric conversion for grains without the exact denomination scale. Do not assume a ready flag proves a real block has been found or paid. Use fee values from the API and keep the two modes separate. No distinct CORS-enabled normalized listing API has been verified for PRL. Direct requests to the internal-style pool.json feed are not supported public integrations (HTTP 403 observed); use api.php.

[Pool guide](README.md) · [All APIs](../API.md)
