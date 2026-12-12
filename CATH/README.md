# CATH mining pool

**Algorithms:** SHA-256d, Scrypt and RandomX · **Operator:** LAJKTO POOL  
[POOL dashboard](https://lajkto.eu/pool/cath.php) · [SOLO dashboard](https://lajkto.eu/pool/cath.php?mode=solo) · [API reference](API.md)

## Mainnet connections

| Algorithm | Production mainnet Stratum |
|---|---|
| SHA-256d | `stratum+tcp://lajkto.eu:43433` |
| Scrypt | `stratum+tcp://lajkto.eu:43434` |
| RandomX | `stratum+tcp://lajkto.eu:43435` |

| Mode | Miner password (mode selector) | Fee | Minimum payout |
|---|---|---:|---:|
| POOL | `x` | 1% | **100 CATH** |
| SOLO | `solo` | 2% | **100 CATH** |

**Mainnet is active. Post-quantum consensus rules have been active since block 4,657.** Use a CATH receiving address as username according to the live connection guide. Shared mode rewards follow accepted work in each round; SOLO rewards the finder after commission. Wallet-level protection of previously held funds may require migration. See [production PQ status](https://lajkto.eu/postquantum/).

**Important distinction:** The public LAJKTO mining service has a **100 CATH** minimum miner payout and an hourly settlement window for mature rewards. The separate [independent operator kit](https://github.com/Fussy91Czc/cath-wallet-parity/releases/tag/cath-pool-v1.2.0) documents a configurable **20 CATH** operator minimum; that is *not* the policy of the public LAJKTO pool.

The pool dashboard provides separate graphs for each algorithm, live statistics, miner lookup, blocks, confirmations and payout history. SHA-256d and Scrypt can be mined with compatible CPU/GPU/ASIC software; RandomX is presented as CPU mining in the dashboard. These are connection options, not profitability promises.

## Public APIs

- [Mainnet POOL stats](https://lajkto.eu/pool/cath.php?data=stats&mode=pool&lang=en)
- [Mainnet SOLO stats](https://lajkto.eu/pool/cath.php?data=stats&mode=solo&lang=en)
- [Payout rules](https://lajkto.eu/cath/mainnet/?lang=en#pool-payouts)

No dedicated normalized listing API or CORS header has yet been verified. See [API.md](API.md) for the existing dashboard JSON format. No CATH HiveOS profile is published in the verified pool HiveOS directory.

[All pools](../README.md)
