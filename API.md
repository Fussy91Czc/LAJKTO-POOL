# Public mining-pool API integration

Last checked: 2026-11-29. Use [pools.json](pools.json) to discover endpoints and mining modes. The manifest contains configuration, not live hashrates, miner counts or block counts.

## Dedicated listing APIs

| Pool | URL | Browser integration | Documentation |
|---|---|---|---|
| ABRS | [abrs-stats.php](https://lajkto.eu/pool/abrs-stats.php) | CORS * | [API reference](ABRS/API.md) |
| LKCT | [lkct-stats.php](https://lajkto.eu/pool/lkct-stats.php) | CORS * | [API reference](LKCT/API.md) |

Use HTTP GET without authentication. Poll no more often than every 30 seconds; longer intervals are fine. Handle non-200 responses, malformed JSON, null/missing fields and stale timestamps as unavailable, not zero. An API response is not proof of Stratum reachability or future payout.

## Dashboard data integrations

| Pool | Public JSON | Notes |
|---|---|---|
| MONERO | [PPLNS](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=pool) / [SOLO](https://lajkto.eu/pool/xmr-data.php?type=pool&mode=solo) | Separate mode requests, H/s; no CORS header observed |
| CATH | [POOL](https://lajkto.eu/pool/cath.php?data=stats&mode=pool&lang=en) / [SOLO](https://lajkto.eu/pool/cath.php?data=stats&mode=solo&lang=en) | Three algorithm lanes, localized display values; no CORS header observed |
| PRL | [FAIR PAY](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) / [SOLO](https://lajkto.eu/pool/prl/api.php?mode=solo&lang=en) | Includes both modes, fees in basis points, string-valued metrics; no CORS header observed |

These dashboard endpoints were observed returning HTTP 200 JSON. They do not have a dedicated stable normalized listing schema or documented cross-origin browser support. Use a server-side adapter and only extract aggregate public metrics. Do not copy wallet identifiers or worker names into a third-party directory. Do not assume all endpoints have identical field names or units.

## Metric rules

- Hashrate: ABRS, LKCT and XMR aggregate listing/dashboard rate fields use H/s. CATH is per algorithm; never add different algorithms' rates to obtain a meaningful total. PRL: preserve native API rate representation and confirm the unit before normalizing.
- Miners: a count of reported wallets/miners is not a count of unique people. Across modes a miner can appear twice.
- Fees: `fee_percent` and `pool_fee_percent` are percentage values; `fee_bps` uses basis points (750 = 7.5%, 25 = 0.25%).
- Blocks: distinguish total found, pending, confirmed and orphaned. Never treat missing data as zero.
- Pool vs network: do not merge other operators into LAJKTO's pool total. LKCT separately reports tracked external pool totals; these are not network-wide unique miners.
- Payouts: use the per-mode denomination and documented settlement rules. PRL grain values are native integer strings; do not convert them without the denomination scale.
- Time: retain original source timestamps and their units; the ABRS directory uses UTC ISO 8601 `updated_at`.
- Privacy: never include individual wallets or worker names in third-party directory statistics. Public Stratum addresses are not wallet addresses.

## Example: ABRS directory

```js
const response = await fetch("https://lajkto.eu/pool/abrs-stats.php");
if (!response.ok) throw new Error("Pool data unavailable");
const data = await response.json();
if (data.coin !== "ABRS" || !data.pool_modes?.prop || !data.pool_modes?.solo)
  throw new Error("Unexpected API schema");
console.log(data.pool.hashrate, data.pool.miners);
console.log(data.pool_modes.prop.fee_percent, data.pool_modes.solo.fee_percent);
```

[Back to LAJKTO POOL](README.md)
