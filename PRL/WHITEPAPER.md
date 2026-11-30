# LAJKTO FAIR PAY: Technical and Economic Whitepaper

**Document version:** 1.0.1  
**Date:** 30 November 2026  
**Operator:** LAJKTO POOL  
**Deployed FAIR PAY reward policy:** v0.7.2 (82.5/10/7.5)  
**Separate SOLO reward policy:** v0.7.1 (0.25% fee)  

[Live pool and rules](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en) · [Public statistics API](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) · [Pool documentation](README.md) · [Česky](WHITEPAPER.cs.md) · [Deutsch – Zusammenfassung](WHITEPAPER.de.md) · [Reproducible mathematical model](fairpay_model.py)

## Abstract

FAIR PAY is an optional mining-pool reward allocation policy for Pearl (PRL). Its objective is to give qualifying smaller miners access to an equal portion of each block reward found by the shared pool, while preserving a performance-related incentive through a separate bonus to the actual block finder. It is not a new consensus algorithm, a fixed-yield investment, PPS, or a claim that every participant earns more than under proportional mining. It creates no additional block rewards. Any redistribution that improves one participant's expected share relative to a same-fee proportional model necessarily reduces another participant's expected share, under the same hashrate and reward assumptions.

This document describes the deployed accounting rules, a mathematically explicit comparison, operational controls and remaining limitations. All numerical examples below express fractions of an actual reward variable; none invents a Pearl block subsidy, network difficulty, price or observed revenue.

## 1. Scope and design goals

Conventional proportional allocation credits more work with a larger expected share. PPLNS and PPS implement different timing and risk arrangements, but neither label alone specifies an exact fee or revenue outcome. FAIR PAY deliberately chooses another allocation objective: equality among eligible wallets for most of the reward, plus an individual reward for finding a valid block.

- Provide an alternative for miners above a minimum contribution threshold.
- Keep the block-finder incentive separate from equal allocation.
- Fund operating costs from a disclosed fee rather than promising external returns.
- Keep SOLO mining separate, available to miners who prefer direct block rewards.
- Make the arithmetic, policy and observed results publicly inspectable.

Decentralization is a design goal, not a proven network outcome. A pool operator remains a point of coordination; the number of wallets does not establish independent ownership or network decentralization.

## 2. Reward definition and exact arithmetic

Let **R** be the positive integer reward in grains recorded for a network-accepted FAIR PAY block under the applicable policy. One PRL equals 100,000,000 grains. R is the reward recognized by the block accounting system, not an assumed constant subsidy. Let E be the frozen set of distinct eligible FAIR PAY wallet addresses at block discovery, N = |E|, and f the verified actual finder wallet. The finder need not be eligible for an equal share.

The current policy (basis points out of 10,000):

| Component | Basis points | Percentage |
|---|---:|---:|
| Equal budget | 8,250 | 82.5% |
| Actual finder bonus | 1,000 | 10% |
| Pool fee | 750 | 7.5% |

Exact integer-grain implementation (floor division):

    F = floor(750 R / 10000)
    B = floor(1000 R / 10000)
    Q = floor(8250 R / 10000)
    S = floor(Q / N) if N > 0 else 0
    A_i = S * 1(i in E) + B * 1(i = f)
    U = R - F - sum(A_i)

F is the operator fee, B the finder bonus, Q the equal budget, S the per-wallet equal entitlement, A_i the wallet's total allocation and U the unallocated reserve. The sum covers the union of E and the finder. The accounting identity is always:

    R = F + sum(A_i) + U,   U >= 0.

Integer truncation and the remainder from division by N are retained in the unallocated reserve, not additional operator revenue. If N = 0, the entire otherwise distributable equal portion remains reserved, together with any rounding remainder; the finder still receives B and the operator receives F. No automatic later distribution of that reserve is promised by this paper.

The allocation is frozen with the policy and evidence at discovery. Later fee changes or a later wallet joining the pool do not retroactively alter an accepted block's claims. Historical blocks under the former 80/10/10 and 85/10/5 policies retain their original terms. A pending allocation is not yet a spendable payment.

### 2.1 Fraction-of-reward examples (ignoring grain rounding)

| Eligible wallets | Each eligible wallet | Eligible finder total | Noneligible finder total |
|---:|---:|---:|---:|
| 1 | 82.5% of R | 92.5% of R | 10% of R |
| 5 | 16.5% of R | 26.5% of R | 10% of R |
| 10 | 8.25% of R | 18.25% of R | 10% of R |
| 25 | 3.3% of R | 13.3% of R | 10% of R |
| 100 | 0.825% of R | 10.825% of R | 10% of R |

The eligible-finder and noneligible-finder columns are alternative cases, not additional simultaneous recipients. For example, with 25 eligible wallets and an eligible finder, 24 wallets receive 3.3% each, the finder receives 13.3%, and the pool receives 7.5%. These are percentages of the actual block reward, not a prediction of the number of PRL paid.

## 3. Eligibility and accepted-work accounting

The deployed ledger evaluates each FAIR PAY wallet using verified shares. A wallet must satisfy all three conditions at discovery:

1. At least 3,600 seconds (60 minutes) of evidenced active mining.
2. Measured rate of at least 15 TH/s (15,000,000,000,000 H/s), based on the most recent 3,600 verified active seconds.
3. A verified share no more than 120 seconds old.

Accepted-work rate is the sum of the verifier's calibrated work units in the eligible window, divided by 3,600 seconds. The pool does not simply accept miner-reported speed. Active time is computed from same-session intervals bracketed by verified shares, then merged across a wallet's workers: simultaneous workers do not multiply elapsed qualification time. A gap of more than 120 seconds in the wallet's verified-share stream resets its activity epoch. Disconnected time and unverified projected work are not credited. Short interruptions are tolerated by the evidence logic, not awarded free activity. A block's own verified finder proof must match its frozen wallet, mode and discovery evidence.

These are wallet-level rules. Multiple devices contributing to one wallet combine work; the system does not automatically prove that two different wallet addresses belong to different people or that a physical GPU is unique. This is important for interpreting equal allocation.

## 4. Mathematical comparison

### 4.1 Assumptions

For a transparent comparison, assume a fixed set of eligible wallets, stable honest hashrates, comparable work efficiency, independent block discoveries and the same aggregate pool hashrate, reward basis and observation interval in both models. Ignore grain rounding, reorganizations and payout delays in the expectation formula. The probability that wallet i finds a particular pool block is approximated by p_i = h_i / H, where h_i is its effective accepted-work rate and H is the sum of all participating FAIR PAY rates, including nonqualifying miners. Actual eligibility, pool membership, rates and block rewards can vary over time.

For N > 0, the expected fraction of a pool block for wallet i is:

    FAIR_i = 0.825 * 1(i in E) / N + 0.10 * p_i.

A hypothetical same-fee 7.5% proportional allocation yields:

    PROP_i = 0.925 * p_i.

For a qualifying wallet:

    FAIR_i - PROP_i = 0.825 * (1/N - p_i).

Thus FAIR PAY raises expected allocation relative to a same-fee proportional model when p_i < 1/N, equals it when p_i = 1/N, and reduces it when p_i > 1/N. This statement concerns the division of rewards, not a new source of revenue. For a noneligible wallet, the equal term is zero and only the finder bonus remains in expectation.

A proportional pool with fee g (expressed as a fraction) gives (1 - g) p_i. For a qualifying FAIR PAY wallet, the comparison is:

    FAIR_i - PROP_g_i = 0.825/N - (0.90 - g) p_i.

For g < 0.90 the break-even hash share is 0.825 / [N(0.90 - g)]. This avoids treating all competing pools as if they charge 7.5%. Real PPLNS/PPS comparisons additionally depend on payout policy, reward definition, fees, luck and counterparty risk. A PPS operator normally assumes block-discovery variance by paying for accepted shares; FAIR PAY makes no such payment promise.

### 4.2 Worked example: smaller miners and a 110 TH/s miner

Consider nine qualifying wallets at 15 TH/s each and one at 110 TH/s. All ten satisfy the active-time rule. Aggregate hashrate H = 245 TH/s. This is an illustrative participant configuration, not measured pool activity.

| Participant | Hash share | Expected FAIR PAY share of R | Expected proportional share of R (7.5% fee) |
|---|---:|---:|---:|
| Each 15 TH/s wallet (9 wallets) | 6.12245% | 8.86224% | 5.66327% |
| 110 TH/s wallet (1 wallet) | 44.89796% | 12.73980% | 41.53061% |
| All miners combined | 100% | 92.5% | 92.5% |
| Pool fee | — | 7.5% | 7.5% |

The small wallet's expected allocation is about 1.565 times its same-fee proportional allocation in this specific fixed scenario. The larger wallet receives about 0.307 times its proportional allocation. Neither ratio is a guarantee of absolute earnings, and neither is a promise that real miners will choose this configuration. If all ten miners contributed equal rates, their expected allocations would match the 7.5%-fee proportional case. More work always increases the expected finder bonus when the total rate of other participants is fixed, but does not increase the eligible equal entitlement.

### 4.3 Block frequency and variance

Let lambda be the expected rate of pool block discoveries per unit time and let R be the reward variable. With fixed rates and constant reward, the expected gross miner allocation per unit time is lambda * R * FAIR_i. Actual block rewards and block frequency can vary. For a fixed number of pool blocks and a fixed R, the per-block finder indicator is approximately Bernoulli(p_i). For an eligible wallet the fixed equal component removes much of the within-block dependence on whether that wallet finds the block, while the 10% finder component remains random. Conditional variance of this per-block allocation is (0.10 R)^2 * p_i * (1 - p_i), under the stated assumptions.

This does not make FAIR PAY a fixed payout or guarantee reduced variance relative to PPS or every proportional/PPLNS implementation. If the pool finds no blocks, it creates no new FAIR PAY block entitlements. Real block-arrival variance, qualification changes and orphaning remain. Increasing aggregate honest pool hashrate generally increases expected block discovery rate, other things equal, but no particular discovery rate is promised.

## 5. Sustainability and honest trade-offs

### 5.1 Miner incentives

The 82.5% equal portion is a deliberate redistribution of already-earned reward among qualifying wallets. It is not interest funded by new participants, and there is no promised yield for depositing money. Miners contribute validated work. A smaller miner may benefit from the allocation rule relative to a proportional alternative; a larger miner may rationally prefer PROP/PPLNS, PPS or SOLO. The model needs voluntary participants who value its distribution rule. It cannot assume that large miners will subsidize the pool.

The threshold reduces access by very small or idle accounts, but also excludes some genuine miners. It may create an incentive to operate near the threshold. In particular, wallet splitting is a serious economic challenge to equal allocation. See Section 7; this is not claimed to be fully solved.

### 5.2 Operator economics

FAIR PAY's 7.5% gross operator allocation is from the actual block reward. The operator must pay infrastructure, maintenance and network payout fees out of its own share. The current configured FAIR PAY payout transaction fee is 0.0001 PRL; the approved maximum is also 0.0001 PRL. It is not deducted from miners' entitlements. A safe simplified operating balance over a period is:

    net operator income = realized operator fees
                          - network payout transaction fees
                          - infrastructure and operating costs.

All terms must use a consistent currency and actual realized values. No minimum number of blocks, exchange rate, profit or operating break-even has been demonstrated here. If reward income is insufficient, the operator may lose money; the fee does not imply guaranteed sustainability. No zero-block period generates new block-based income. An economically viable pool must attract enough genuine work and keep expenses manageable.

### 5.3 Alternative: separate SOLO

SOLO is provided on port 34110, independent of FAIR PAY port 34100. Its policy is a 25-basis-point (0.25%) fee and a direct coinbase allocation to the finder of the remaining reward (nominally 99.75%). The integer fee is rounded down. No FAIR PAY qualification or 0.5 PRL pool payout threshold applies. The reward must mature for 100 confirmations. SOLO activity does not enter the FAIR PAY eligibility set or its equal budget.

## 6. Accounting, settlement and controls

- The ledger accepts trusted verifier output, checks mode, session and current job/tip, and rejects stale evidence. A canonical proof is globally unique in the share ledger; replaying the same proof is not a second credited contribution.
- A network-accepted block is recorded with its frozen finder proof, eligibility decisions, reward policy, fee and per-wallet integer allocations. Accounting uses a transaction and an audit hash chain. Database constraints protect recorded amounts/identities against ordinary mutation. These are operator-side controls, not a claim of a decentralized or externally immutable audit log.
- Block allocations are pending until the canonical block reaches 100 confirmations. Reorganizations void or freeze affected claims as applicable and revoke payment permission when maturity is lost. Exceptional reconciliation must be audited.
- FAIR PAY minimum payout is 0.5 PRL (50,000,000 grains). An entitlement below the threshold is not a confirmed on-chain payment. Configured payment confirmation requirements (6) are distinct from block reward maturity (100).
- Operator fees fund network payout costs. Distinguish recorded claims, reserved funds, broadcast transactions and confirmed payouts. No payout should be represented as complete solely because it was planned.
- Public statistics: [dashboard](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en), [rules](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#rules), [blocks](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#blocks), [payouts](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en#payouts), [API](API.md).

## 7. Security, incentive compatibility and unresolved risks

A share verifier proves accepted work, not the physical identity of the miner or hardware. One active FAIR PAY wallet per participant is the intended participation rule. The current verified accounting code groups eligible workers by wallet and prevents duplicate proofs, but neither establishes unique human identity across distinct wallets nor makes all multi-wallet participation impossible. A physical GPU cannot be uniquely identified from ordinary Stratum evidence alone. Distinct wallets supplying distinct valid shares may be counted independently. This is a material Sybil/splitting risk, not a solved property.

Further work should evaluate privacy-preserving participation verification, clear appeals, false-positive risks, switching rules and auditability before claiming person-level enforcement. Controls must not falsely assume that two miners sharing an IP address are one person. Changes require separate implementation, testing, policy versioning and public notice.

Other material risks include pool underutilization, higher-than-expected infrastructure costs, variable reward and network difficulty, operator custody until settlement, reorganizations, implementation bugs, API data staleness and market/price volatility. Public logs, proof verification and deterministic arithmetic reduce certain risks; they do not eliminate operator trust or prove universal profitability.

## 8. Verification and current deployment status

Production configuration and arithmetic were inspected on 30 November 2026. Recorded deployment evidence for the 29 November FAIR PAY v0.7.0 release reports 247 automated tests passed; the subsequent SOLO v0.7.1 deployment reports 251. These are operator-reported deployment results, not an independent external audit. Before the fee revision, a further 638 deterministic arithmetic comparisons were run against the then-deployed v0.7.0 distribution function on 30 November, using synthetic integer-grain inputs, eligible set sizes 0, 1, 2, 10, 25 and 100, eligible and noneligible finders where applicable, and randomized positive rewards. All 638 passed, including conservation of the reward and rounding-reserve consistency. These are mathematical checks, not mined blocks or simulated profit evidence. The subsequent v0.7.2 fee revision passed 252 automated tests, including all three historical/current fee policies and candidate recovery, and was deployed and verified on 30 November 2026 at 08:51:42 UTC.

At the time of the 30 November inspection, the public API returned both mining modes ready, mining and payouts active, current statistics and zero reported blocks and paid grains in both modes. The status field remained development. No production block or successful production payout under the new policy had been demonstrated by this observation. Operational readiness and tests are not proof of actual production settlement. The first accepted block and its confirmed allocation and payment records are still necessary milestones.

The public [reference model](fairpay_model.py) independently reproduces the published allocation mathematics and illustrative economic example. It neither contacts the pool nor processes real funds. Run it with Python 3 to verify the examples.

## 9. Conclusion

FAIR PAY is a voluntary, explicitly redistributive alternative. It does not claim that a lower hashrate generates more work, that every miner earns more, or that its economics are universally superior. It aims to change how actual collective mining rewards are shared among verified eligible wallets while preserving a finder incentive. Its success depends on honest participation, economically sustainable operation, effective controls and real publicly observable results.

Constructive criticism of the assumptions, implementation and economics is welcome. Evidence of live performance must take priority over predictions.

**LAJKTO FAIR PAY | Unity is strength.**
