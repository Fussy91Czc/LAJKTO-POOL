# Pearl (PRL) mining pool

**Operator:** LAJKTO POOL  
[FAIR PAY dashboard](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en) · [SOLO dashboard](https://lajkto.eu/pool/prl/?mode=solo&lang=en) · [API reference](API.md) · [Technical whitepaper](WHITEPAPER.md) · [Česky](WHITEPAPER.cs.md)

## Mining modes

| Mode | Stratum URL | Fee | Minimum payout |
|---|---|---:|---|
| FAIR PAY | `stratum+tcp://lajkto.eu:34100` | 7.5% | 0.5 PRL |
| SOLO | `stratum+tcp://lajkto.eu:34110` | 0.25% | Direct block payment; no FAIR PAY payout threshold |

### FAIR PAY (policy v0.7.2)

- 82.5% of the actual block reward is divided equally among eligible wallets.
- 10% goes to the actual finder; an eligible finder receives both the equal share and the finder bonus.
- 7.5% funds the pool. The pool covers network payout fees from its own share.
- Eligibility: at least 15 TH/s and 60 minutes of verified active mining; interruptions up to 120 seconds are tolerated under the rules.
- With no eligible wallets, the 82.5% portion stays in reserve under the policy.
- 100 confirmations for reward maturity; minimum payment 0.5 PRL.

FAIR PAY is voluntary, not a guarantee of higher mining income. Additional hashrate can increase the expected frequency of finder bonuses. Use one active FAIR PAY wallet per participant under the intended policy; do not assume wallet/physical-GPU identity enforcement is proven merely from the public statistics.

### SOLO (policy v0.7.1)

99.75% of the valid block reward goes directly to the finder; 0.25% goes to the pool. The fee is rounded down to the smallest native unit. Reward spendability requires 100 confirmations. No FAIR PAY qualification threshold applies to SOLO. Its statistics and rewards are tracked separately.

## APIs and miner connections

- [FAIR PAY statistics JSON](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en)
- [SOLO statistics JSON](https://lajkto.eu/pool/prl/api.php?mode=solo&lang=en)
- [FAIR PAY rules and dashboard](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#rules)
- [Blocks](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#blocks) · [Payouts](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#payouts)

| HiveOS profile | FAIR PAY | SOLO |
|---|---|---|
| SRBMiner | [JSON](https://lajkto.eu/pool/hiveos/lajkto-prl-fairpay.json) | [JSON](https://lajkto.eu/pool/hiveos/lajkto-prl-solo.json) |
| ForgeMiner | [JSON](https://lajkto.eu/pool/hiveos/lajkto-prl-fairpay-forgeminer.json) | [JSON](https://lajkto.eu/pool/hiveos/lajkto-prl-solo-forgeminer.json) |

The public API reports both modes, including readiness, fees, wallet and worker counts, native hashrate metrics and block/payment statistics. It retains a development status field; integrations must read readiness and current statistics rather than inferring that all production payout paths have been proven by a real block. No dedicated normalized listing endpoint with verified CORS has yet been published.

[API reference](API.md) · [All pools](../README.md)

## Technical whitepaper

The [technical and economic whitepaper](WHITEPAPER.md) documents exact integer allocation, eligibility, comparative economics, examples based on percentages of actual block rewards, settlement, verification and unresolved identity risks. Also available in [Czech](WHITEPAPER.cs.md), with a [German summary](WHITEPAPER.de.md) and a [standalone reproducible mathematical model](fairpay_model.py).

## Planned promotional campaign (not active)

Shared daily fund: paused (0 PRL) below 5 PH/s (5,000 TH/s), 3 PRL from 5 PH/s to below 50 PH/s, 5 PRL from 50 PH/s, 10 PRL above 100 PH/s (maximum; highest applicable tier only). The verified average over the completed UTC day determines the tier (FAIR PAY only, no SOLO); pauses do not affect already earned amounts or regular mining rewards. Separate performance incentives under consideration: 0.05 PRL/day above 80 TH/s, 0.1 PRL/day above 500 TH/s, capped at 0.1 PRL/day per participant, with no upper individual hashrate limit. Every eligible wallet above 500 TH/s qualifies for the highest nominal tier when the campaign is active and all conditions are met. The distinct aggregate campaign cutoff remains 500 PH/s total FAIR PAY hashrate. Neither promotion is enabled or a current guaranteed payment. Funding, verified daily activity, participant identity controls and settlement must be completed before activation. Regular mining entitlements are never used as promotion funds.

## Reproducible economics (whitepaper v1.3.0)

[English whitepaper](WHITEPAPER.md#9-economic-scale-miner-profitability-and-proposed-incentives) · [Český whitepaper](WHITEPAPER.cs.md) · [Deutsche Zusammenfassung mit Wirtschaftstabellen](WHITEPAPER.de.md) · [Economic inputs, 2026-11-30](economic_snapshot.json) · [Standalone economic scenario calculator](fairpay_economics.py).

The expanded whitepaper separates deployed block rewards from both inactive bonus proposals, models block-discovery probability, 50,000-wallet economics, competing proportional rewards, electricity, fee funding and stress scenarios. It uses a dated external statistics snapshot and derives the mean observed emission per block rather than assuming a fixed reward. No personal or non-pool income is part of the operating model.

## DYNAMIC POOL FEE — public founder commitment

FussyCraft publicly commits to progressively reducing the FAIR PAY fee from 7.5% to a target of 2% when actual confirmed fee revenue can sustainably fund operations, applicable bonuses and reserves with a positive operating balance. Each reduction increases the equal-share allocation while keeping the finder bonus at 10%. See the [English public pledge and review rule](WHITEPAPER.md#10-dynamic-pool-fee--public-commitment), [Czech version](WHITEPAPER.cs.md#10-dynamic-pool-fee-veřejný-závazek) and [German summary](WHITEPAPER.de.md#dynamic-pool-fee-öffentliche-verpflichtung). The active fee remains 7.5%; no reduction or promotional payout is activated by this documentation update.

## FRIDAY COMMUNITY BONUS — public founder commitment

Every Friday, 10% of actual positive weekly net FAIR PAY operator surplus after documented costs, bonus commitments, liabilities and required reserve top-ups is earmarked for equal distribution among active qualifying FAIR PAY miners only. Inactive historical wallets and SOLO-only miners do not qualify. A net weekly surplus of 200 PRL yields a community fund of 20 PRL, not an assumed block reward. The pledge also applies as fees fall toward 2%. See the [English rules](WHITEPAPER.md#11-friday-community-bonus--public-commitment), [Czech rules](WHITEPAPER.cs.md#11-friday-community-bonus-veřejný-závazek) and [German rules](WHITEPAPER.de.md#friday-community-bonus-öffentliche-verpflichtung). The public commitment is published; the weekly settlement and payment system is not yet active. Existing economic tables precede this weekly allocation and further expenses.
