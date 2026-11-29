# CATH mining pool

**Algorithms:** SHA-256d, Scrypt and RandomX · **Operator:** LAJKTO POOL  
[POOL dashboard](https://lajkto.eu/pool/cath.php) · [SOLO dashboard](https://lajkto.eu/pool/cath.php?mode=solo) · [API reference](API.md)

## Mainnet connections

| Algorithm | Mainnet Stratum | Testnet Stratum |
|---|---|---|
| SHA-256d | `stratum+tcp://lajkto.eu:43433` | `stratum+tcp://lajkto.eu:43333` |
| Scrypt | `stratum+tcp://lajkto.eu:43434` | `stratum+tcp://lajkto.eu:43334` |
| RandomX | `stratum+tcp://lajkto.eu:43435` | `stratum+tcp://lajkto.eu:43335` |

| Mode | Miner password (mode selector) | Fee | Minimum payout |
|---|---|---:|---:|
| POOL | `x` | 1% | 20 CATH |
| SOLO | `solo` | 2% | 20 CATH |

Use a CATH receiving address as username according to the live connection guide. Shared mode rewards follow accepted work in each round; SOLO rewards the finder after commission. Select the correct algorithm and network. Testnet does not represent mainnet balances or earnings.

The pool dashboard provides separate graphs for each algorithm, live statistics, miner lookup, blocks, confirmations and payout history. SHA-256d and Scrypt can be mined with compatible CPU/GPU/ASIC software; RandomX is presented as CPU mining in the dashboard. These are connection options, not profitability promises.

## Public APIs

- [Mainnet POOL stats](https://lajkto.eu/pool/cath.php?data=stats&mode=pool&lang=en)
- [Mainnet SOLO stats](https://lajkto.eu/pool/cath.php?data=stats&mode=solo&lang=en)
- [Payout rules](https://lajkto.eu/cath/mainnet/?lang=en#pool-payouts)
- [Testnet dashboard](https://lajkto.eu/pool/cath.php?network=testnet&lang=en)

No dedicated normalized listing API or CORS header has yet been verified. See [API.md](API.md) for the existing dashboard JSON format. No CATH HiveOS profile is published in the verified pool HiveOS directory.

[All pools](../README.md)
