# LAJKTO FAIR PAY: Technical and Economic Whitepaper

**Document version:** 1.4.2  
**Date:** 3 December 2026  
**Operator:** LAJKTO POOL  
**Deployed FAIR PAY reward policy:** v0.7.2 (82.5/10/7.5)  
**Separate SOLO reward policy:** v0.7.1 (0.25% fee)  

[Live pool and rules](https://lajkto.eu/pool/prl/?mode=fairpay&lang=en) · [Public statistics API](https://lajkto.eu/pool/prl/api.php?mode=fairpay&lang=en) · [Pool documentation](README.md) · [Česky](WHITEPAPER.cs.md) · [Deutsch – Zusammenfassung](WHITEPAPER.de.md) · [Reproducible mathematical model](fairpay_model.py)

## Abstract

FAIR PAY is an optional mining-pool reward allocation policy for Pearl (PRL). Its objective is to give qualifying smaller miners access to an equal portion of each block reward found by the shared pool, while preserving a performance-related incentive through a separate bonus to the actual block finder. It is not a new consensus algorithm, a fixed-yield investment, PPS, or a claim that every participant earns more than under proportional mining. It creates no additional block rewards. Any redistribution that improves one participant's expected share relative to a same-fee proportional model necessarily reduces another participant's expected share, under the same hashrate and reward assumptions.

This document describes the deployed accounting rules, a mathematically explicit comparison, operational controls and remaining limitations. The exact allocation examples use the actual reward variable. Section 9 adds a dated public network-statistics reference and explicitly illustrative price, cost and adoption assumptions, without inventing a fixed Pearl block reward or claiming realized revenue.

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

## 9. Economic scale, miner profitability and proposed incentives

### 9.1 Reproducible reference scenario

Reference observation: [PearlSonar pool statistics](https://pearlsonar.com/pools), retrieved 30 November 2026, displayed chain tip 150,554. The provider reported a network-rate estimate of **98.16 EH/s**, **443 blocks** and **943,945 PRL emission** in its rolling 24-hour window. Its displayed coverage label was 98% on listed pools; the network-rate estimate is used as reported, not as an independently reconstructed global total. [Pearlchain.live](https://pearlchain.live/hashrate) independently describes the equivalent work-rate estimate and difficulty adjustment. These are moving metrics, not fixed protocol constants. Archive of the numerical inputs: [economic_snapshot.json](economic_snapshot.json). Reproduce calculations or substitute newer inputs with [fairpay_economics.py](fairpay_economics.py).

For a numerical scenario, the observed emission divided by observed blocks gives **2,130.801354 PRL per block**. This is a derived mean of reported issuance, NOT an invented fixed block subsidy, a promise of actual reward or an observed LAJKTO block. Transaction fees and other differences in actual coinbase reward may change the realized amount. The accounting system always uses the actual accepted block reward as defined in section 2.

Assume 30 days, constant network work rate G = 98,160,000 TH/s, D = 443 blocks/day, I = 943,945 PRL/day, comparable calibrated work units, uninterrupted mining and a fixed population of N qualifying wallets. Let H be their total effective rate in TH/s, a = H/N their average rate, h the focal miner's rate. Assume the pool is already included in G; if H is newly added to the network, increase the denominator accordingly. Price 37 CZK/PRL, electricity 5 CZK/kWh and 100 W total attributable system consumption are **illustrative inputs**, not verified tariffs or a promised exchange rate. Comparison fee 1% is an illustrative proportional alternative, not a promise of any particular provider's payout.

    expected blocks in T days = T * D * H / G
    P(at least one block) ≈ 1 - exp(-expected blocks)
    expected gross PRL received by pool = T * I * H / G
    expected equal share per wallet = T * I/G * 0.825 * a
    expected finder bonus for wallet = T * I/G * 0.10 * h
    expected conventional allocation (1% fee) = T * I/G * 0.99 * h
    gross operator fee = T * I/G * 0.075 * H

This is a stationary proportional-work approximation with Poisson block arrivals; network adjustments, stochastic share estimates, downtime, qualification changes, orphaning and reward changes affect results. It predicts accrual, not a payment date or market profit. Actual accounting uses integer grains and observed rewards rather than these rounded expectations.

### 9.2 Proposed bonus campaign — NOT ACTIVE

The deployed block policy remains 82.5% equal, 10% finder, 7.5% operator. Both promotions below are separate proposals, not deductions from miner entitlements or a current guaranteed payment.

| Verified aggregate FAIR PAY rate | Planned shared fund/day | 30-day maximum at that tier |
|---|---:|---:|
| Below 5 PH/s (5,000 TH/s) | 1 PRL | 30 PRL |
| 5 to below 50 PH/s | 3 PRL | 90 PRL |
| 50–100 PH/s inclusive | 5 PRL | 150 PRL |
| Above 100 PH/s | 10 PRL | 300 PRL |

The shared promotional fund is 1 PRL/day below 5,000 TH/s (5 PH/s), and 3 PRL/day starts at 5 PH/s inclusive. Use the verified average FAIR PAY hashrate for the completed UTC day, excluding SOLO. Short spikes and retroactive cancellation of earned rewards are excluded. This does not change standard block rewards or the separate performance bonus. The campaign remains disabled until funded and verified settlement is available.

At 5 PH/s the reference model expects 108.18 PRL in operator fees over 30 days against 90 PRL for the shared fund if paid every day: a mean margin of 18.18 PRL before costs. The probability of at least one pool block is about 49.2% over 30 days, so the campaign cannot rely on fees arriving in time.

At 50 TH/s, the same model estimates 1.08 PRL in operator fees in 30 days against 30 PRL for the starter fund, a shortfall of about 28.92 PRL before costs. The 1 PRL/day tier covers itself in expectation near 1.39 PH/s before costs and separate incentives. With 56 PRL in dedicated available funds and no replenishment, the campaign can cover 56 starter days or 18 full days at 3 PRL/day, before fees.

The shared fund is one daily pool-wide budget, not an amount for each miner. Highest applicable tier only; at 50 PH/s the 5 PRL tier starts, at exactly 100 PH/s it remains 5 PRL. The 10 PRL tier is the ceiling. At the example valuation the 30-day limits are 3,330 / 5,550 / 11,100 CZK. With N eligible recipients, the nominal individual shared bonus is the daily budget divided by N, rounded down in grains; no participants means no allocation. No automatic carryover is assumed.

| Verified rate per participant | Proposed performance bonus/day | 30-day maximum per participant |
|---|---:|---:|
| Up to 80 TH/s inclusive | 0 | 0 |
| Above 80 through 500 TH/s inclusive | 0.05 PRL | 1.5 PRL |
| Above 500 TH/s | 0.1 PRL | 3 PRL |

Every qualified wallet above 500 TH/s receives the highest nominal performance tier of 0.1 PRL/day when the campaign is active and its conditions are met, without an upper individual hashrate limit (for example 501, 1,000 or 10,000 TH/s). This is a cap on the bonus amount, not on the miner's computing power. The performance tiers do not accumulate. The 0.1 PRL/day individual cap applies only while aggregate FAIR PAY rate is at most 500 PH/s; above 500 PH/s the performance incentive is off. This cutoff is for the individual performance incentive, not the shared daily fund. Proposed settlement uses a verified completed UTC-day average, recomputes tiers daily (including downward changes), and freezes that day's eligibility and liabilities. Measurement window, participant-level verification, daily activity rules, funding and settlement integration still require completion. The 60-minute block eligibility gate is not proof of full-day mining. No automatic payment or accrual is currently enabled.

Funding must be segregated and sufficient for all approved liabilities, transaction fees and operating reserves. Use only confirmed available operator funds or separately committed promotional funds; never use the equal-share reserve or ordinary miners' claims. Before announcing any guaranteed rate, fully fund the campaign for its promised duration. If a funded budget cap or proportional scaling is chosen, disclose it before work is accepted; do not reduce already-earned claims retroactively. A proposed cap based on available confirmed fees is a safety option, not an adopted payment rule. Stop new campaign commitments before funds run out. Preserve auditability, unique day settlement, idempotency and one verified participant / one eligible wallet.

### 9.3 Scaling from 10 to 100,000 qualifying wallets

The following homogeneous 15 TH/s scenario uses no other operator income. Performance bonus is zero for this composition. Shared fund costs assume full funding and activation on every modeled day.

| Qualified wallets | Pool PH/s | Expected blocks / 30 d | P(≥1 block) | Fee PRL | Shared fund PRL | Fee less fund PRL |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 0.150 | 0.020 | 2.01% | 3.25 | 30 | -26.75 |
| 100 | 1.500 | 0.203 | 18.38% | 32.46 | 30 | 2.46 |
| 500 | 7.500 | 1.015 | 63.78% | 162.28 | 90 | 72.28 |
| 1,000 | 15.000 | 2.031 | 86.88% | 324.55 | 90 | 234.55 |
| 1,500 | 22.500 | 3.046 | 95.25% | 486.83 | 90 | 396.83 |
| 10,000 | 150.000 | 20.309 | >99.99% | 3,245.53 | 300 | 2,945.53 |
| 50,000 | 750.000 | 101.543 | >99.99% | 16,227.66 | 300 | 15,927.66 |
| 100,000 | 1,500.000 | 203.087 | >99.99% | 32,455.32 | 300 | 32,155.32 |

At the reference work rate, one expected block per 30 days requires approximately 7.386 PH/s (only 63.2% probability of at least one); 95% probability requires about 22.126 PH/s. A mean reference block yields 159.81 PRL in operator fees before costs. That covers a 90 PRL or 150 PRL shared monthly fund on paper if a block of this size is actually accepted and its fee becomes available; it does not cover 300 PRL. Two such blocks would cover 300 PRL before expenses. An expected number is not a guaranteed minimum. Startup financing and maturity delays matter even if a long-run forecast is positive. At the base rate, expected fees alone equal a 3 PRL/day fund near 4.160 PH/s, before other costs.

At a fixed average hashrate, doubling qualified participants doubles expected pool block frequency and halves the equal allocation per block. Expected equal earnings per participant per month stay unchanged. A higher headcount alone cannot improve long-run miner economics. A shared fixed bonus per participant declines with population.

### 9.4 Scale case: 50,000 continuously qualifying wallets

The nominal equal allocation per accepted block is 82.5% / 50,000 = 0.00165% of its actual reward. Using only the reference mean, that would be 0.03515822 PRL (about 1.30 CZK). Actual integer allocations depend on each block. This is a hypothetical adoption scenario, not measured LAJKTO participation or demonstrated server capacity.

| Average TH/s | Pool PH/s | Blocks/day | Blocks/30 d | Operator fee PRL/30 d |
| --- | ---: | ---: | ---: | ---: |
| 15 | 750 | 3.38 | 101.54 | 16,227.66 |
| 30 | 1,500 | 6.77 | 203.09 | 32,455.32 |
| 40 | 2,000 | 9.03 | 270.78 | 43,273.76 |
| 60 | 3,000 | 13.54 | 406.17 | 64,910.64 |
| 110 | 5,500 | 24.82 | 744.65 | 119,002.85 |

Expected gross monthly PRL for a qualifying wallet, including its **expected** 10% finder incentive, excluding both promotional bonuses:

| Average TH/s | 15 TH/s | 30 TH/s | 60 TH/s |
| --- | ---: | ---: | ---: |
| 15 | 4.00 | n/a | n/a |
| 30 | 7.57 | 8.01 | 8.87 |
| 40 | 9.95 | 10.39 | 11.25 |
| 60 | 14.71 | 15.15 | 16.01 |
| 110 | 26.61 | 27.05 | 27.91 |

n/a means the comparison is mathematically infeasible: an exactly 15 TH/s average across an entirely qualified population cannot include a higher-rate wallet if all others must provide at least 15 TH/s. A 40 TH/s mean is possible only if actual participating work supports it.

At 50,000 qualified wallets, even the 15 TH/s minimum implies 750 PH/s. Hence the proposed individual performance bonus is OFF throughout this scale case. The shared fund at its 10 PRL/day cap would add just 0.006 PRL per wallet per 30 days, if fully funded and activated. The value comes primarily from collective accepted work, not the marketing fund.

### 9.5 Comparison at 50,000 wallets, average 40 TH/s

The 2 EH/s pool is estimated to find 270.78 blocks per month; the equal-only expected allocation is 9.5202 PRL. The table keeps active mining rewards and the hypothetical promotion separate. Monthly electricity example: 100 W × 720 hours × 5 CZK/kWh = 360 CZK. Actual power varies by hardware, system and efficiency.

| Miner TH/s | Equal PRL | Finder expected PRL | FAIR PAY PRL | Planned promo PRL | Total CZK incl. promo | 1% PROP CZK | FAIR PAY less electricity CZK |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 9.5202 | 0.4327 | 9.9530 | 0.006 | 368.48 | 158.51 | 8.48 |
| 30 | 9.5202 | 0.8655 | 10.3857 | 0.006 | 384.49 | 317.02 | 24.49 |
| 40 | 9.5202 | 1.1540 | 10.6742 | 0.006 | 395.17 | 422.70 | 35.17 |
| 60 | 9.5202 | 1.7310 | 11.2512 | 0.006 | 416.52 | 634.05 | 56.52 |
| 110 | 9.5202 | 3.1734 | 12.6936 | 0.006 | 469.89 | 1,162.42 | 109.89 |

The last column assumes the promotional amount is funded and subtracts electricity only. Without the proposed promotion, subtract its CZK value as well. A 15 TH/s miner's expected gross incl. funded promo is 368.48 CZK, versus 158.51 CZK on the illustrative 1%-fee pool. With 100 W at 5 CZK/kWh, expected surplus is only 8.48 CZK before hardware costs. At the expected pool block count but with no individual finder bonus, the illustrative result is -7.53 CZK. The miner's own monthly probability of finding a block is about 0.203%, so a rare finder bonus must NOT be confused with ordinary monthly cash receipts. In addition, actual pool block count is random. The 0.5 PRL minimum and maturity rules also affect settlement timing.

Without promotions, break-even against an illustrative 1% proportional pool requires 0.825a + 0.10h ≥ 0.99h, or h ≤ (0.825/0.89)a. At a = 40 TH/s this is about 37.08 TH/s. Above that rate the proportional alternative has higher modeled gross expected reward. At a = h all miners earn 92.5% of the proportional gross reward before competitor fees; a 1%-fee alternative pays 99%. The result is redistribution, not extra work. Higher-rate participants must voluntarily choose the arrangement; the assumed average cannot be taken for granted. Break-even electricity price = gross CZK / kWh, and profitability must also subtract hardware wear, cooling, taxes where applicable and other costs. No scenario proves profitability for every GPU.

### 9.6 Performance bonus funding and stress test

At the reference yield, 7.5% expected fee per TH/s per day is 0.000721229 PRL. A 0.05 PRL daily bonus breaks even on attributable expected fee near 69.33 TH/s; a 0.1 PRL bonus near 138.65 TH/s. The latter threshold is well below its >500 TH/s eligibility gate. These are expected fee contributions, not actual money received by the pool from an individual.

| Miner TH/s | Fee contribution PRL/day | Performance PRL/day | Remainder PRL/day |
| --- | ---: | ---: | ---: |
| 15 | 0.01082 | 0.00 | 0.01082 |
| 80 | 0.05770 | 0.00 | 0.05770 |
| 81 | 0.05842 | 0.05 | 0.00842 |
| 110 | 0.07934 | 0.05 | 0.02934 |
| 250 | 0.18031 | 0.05 | 0.13031 |
| 500 | 0.36061 | 0.05 | 0.31061 |
| 501 | 0.36134 | 0.10 | 0.26134 |
| 600 | 0.43274 | 0.10 | 0.33274 |
| 1,000 | 0.72123 | 0.10 | 0.62123 |

This table assumes total pool rate is within the 500 PH/s cutoff and full funding. Fees must also cover the shared fund and costs. The worst composition near a tier boundary can consume most of the fee; a change in network yield can make even positive examples negative. Homogeneous groups just below or at 500 PH/s:

| TH/s per wallet | Wallets | Pool PH/s | Fee PRL/30 d | Performance PRL/30 d | Shared fund PRL | Remainder PRL | Remainder at −25% yield |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 33,333 | 499.995 | 10,818.33 | 0.00 | 300 | 10,518.33 | 7,813.75 |
| 81 | 6,172 | 499.932 | 10,816.97 | 9,258.00 | 300 | 1,258.97 | -1,445.27 |
| 85 | 5,882 | 499.970 | 10,817.79 | 8,823.00 | 300 | 1,694.79 | -1,009.66 |
| 110 | 4,545 | 499.950 | 10,817.36 | 6,817.50 | 300 | 3,699.86 | 995.52 |
| 600 | 833 | 499.800 | 10,814.11 | 2,499.00 | 300 | 8,015.11 | 5,311.58 |

The last column reduces expected fee yield per TH/s by 25% (for example due to higher difficulty or lower issuance) while retaining full nominal bonus liabilities. It demonstrates why the 500 PH/s cutoff and 7.5% fee are not sufficient on their own. The shared fund is still 300 PRL/month in these cases. No profit calculation may treat expected future fees as funds available today. Actual cash planning must use realized mature fees, verified reserves, operating costs and promotion commitments. Full performance-bonus costs require the full distribution of participant hashrates, not merely the mean.

### 9.7 Interpretation and limitations

For 50,000 wallets averaging 40 TH/s, 7.5% expected gross operator fees are 43,273.76 PRL per 30 days. Less the planned shared fund of 300 PRL, the theoretical balance is 42,973.76 PRL before infrastructure, network fees, reserve requirements, taxes and other expenses; no individual performance bonus at this scale. This is not realized profit. The assumed adoption is substantial and unproven; economic incentives can change the mix of miners, and scaling verification, network traffic, storage and settlement to such a population requires separate load tests.

If all 2 EH/s in this example were genuinely new work, use G + 2 EH/s rather than G, reducing the block and fee forecasts by roughly 2% under constant issuance; a larger global shift, reduced issuance or reduced PRL price can change profitability substantially. Observed network statistics must be refreshed before financial decisions.

The economic result is twofold: FAIR PAY can improve relative earnings of smaller contributors in a sufficiently strong voluntary team, and predictable marketing liabilities can support adoption. It does NOT prove that higher-rate participants will join, that the pool will find a minimum number of blocks, that the promotion can be financed from forecast income, or that miners will cover electricity. Both promotions remain disabled until a separately funded, verified settlement implementation is approved. The reference model is an analysis tool, not a payout engine.

## 10. DYNAMIC POOL FEE — public commitment

### Founder's public pledge

I, FussyCraft, founder of LAJKTO, publicly commit to sharing the benefits of the sustainable growth of LAJKTO FAIR PAY with its mining community. The current 7.5% FAIR PAY fee funds development, operations, network payout costs, funded bonus programs and financial stability.

Once actual, confirmed PRL fee revenues sustainably cover the pool's operating expenses and applicable bonus commitments, with sufficient financial reserves and a positive operating balance, LAJKTO will begin gradually reducing the FAIR PAY pool fee toward a target of **2%**. Each reduction returns the corresponding portion of the actual block reward to the equal-share budget for eligible miners. The 10% finder bonus remains unchanged.

The decision is based on actual financial results, not hypothetical hashrate, projected blocks or unrealized revenue. The community will be informed of the review results, reasons for any delay, and each approved fee change before it takes effect. This is a public commitment to conditional, sustainable fee reductions, not a promise of a specific date or guaranteed mining income.

**FussyCraft | Founder of LAJKTO | 30 November 2026**

### Financial review rule

- Review the FAIR PAY operating balance after each completed 30-day review period. Count only mature, realized, available operator fee proceeds in PRL. Convert actual non-PRL operating expenses consistently at documented settlement or valuation rates; do not count unrealized token appreciation as revenue.
- Before a reduction, cover applicable shared and performance bonus liabilities, ordinary infrastructure and maintenance expenses, network payout fees, other applicable operating liabilities and a documented adequate reserve for reward variability. The profitability test must also account for the planned bonuses that would apply at that scale; merely leaving them disabled does not establish that the pool can finance them. Miner entitlements and the unallocated block reward reserve are never used for this purpose.
- Begin reducing the fee at the first review at which the pool demonstrably finances operations and applicable bonuses from fee revenues, has a sustainable positive operating balance, and the next lower rate is viable under conservative assumptions based on observed results. External startup subsidies alone do not establish self-financing.
- Reduce gradually, normally by 0.5 percentage points, or by smaller sustainable steps where appropriate, to the target of 2%. Continue reviewing and lowering the fee while the conditions remain met. Do not silently restore a higher fee; any exceptional future change requires separate public justification and an announced policy update.
- Report aggregate revenues, costs, bonus funding, reserve adequacy, decisions and effective dates, without revealing private personal or financial information. If the conditions are not met, publish the reason and review again. No change is retroactive: the policy at block discovery remains binding.
- Each actual fee change must be versioned, tested, announced and applied consistently to accounting, public APIs and documentation. Current 7.5% fee remains active until the first approved cut. SOLO remains at 0.25%. Both promotional campaigns remain inactive pending their separately funded, verified settlement implementation.

With the finder share fixed at 10%, the equal-share budget is 90% minus the current pool fee.

| Stage (illustrative) | Equal share | Finder | Pool fee |
|---|---:|---:|---:|
| Current deployed policy | 82.5% | 10% | 7.5% |
| Intermediate example | 83% | 10% | 7% |
| Intermediate example | 85% | 10% | 5% |
| Intermediate example | 87% | 10% | 3% |
| Target policy | 88% | 10% | 2% |

The intermediate stages illustrate direction, not a dated schedule. At the target, an additional 5.5 percentage points of each actual block reward go to eligible miners' equal-share budget. Existing economic scenarios in this whitepaper use the current 7.5% fee, not a forecast of the future 2% policy.

## 11. FRIDAY COMMUNITY BONUS — public commitment

### Founder's public pledge

I, FussyCraft, founder of LAJKTO, publicly commit to returning **10% of the positive, actually realized weekly net operating surplus of LAJKTO FAIR PAY** to its active, qualifying miners every Friday.

The more PRL the pool has left after all legitimate operating expenses and other applicable commitments have been covered, the more it returns to the active mining community. This is separate from the regular block allocation, the finder bonus, the proposed daily shared fund and performance incentives, and remains part of the public commitment as the pool fee is gradually reduced toward 2%.

**FussyCraft | Founder of LAJKTO | 30 November 2026**

### Settlement rule

- The calculation uses only realized, mature, available FAIR PAY operator fee proceeds attributable to the closed weekly period, net of documented operating expenses, network payment fees, applicable bonus commitments, other liabilities and necessary reserve top-ups. Previous losses and unfunded obligations must be accounted for before declaring a distributable surplus. Do not count projected rewards, miner entitlements, the unallocated block reward reserve, deposits or unrealized token appreciation. Do not count revenue or costs twice.
- If the resulting net surplus is positive, allocate 10% to the Friday community bonus. If the result is zero or negative, there is no new Friday bonus. The remaining 90% is retained by the operator after this distribution. Amounts are calculated in integer grains, rounded down.
- The bonus is shared equally among **active qualifying FAIR PAY miners only**, one eligible wallet per verified participant, regardless of individual hashrate above the qualification threshold. Historic or inactive wallets, SOLO-only participants and duplicate identities do not qualify. The ordinary FAIR PAY gate of at least 15 TH/s and 60 minutes of evidenced active mining applies. A proposed additional weekly eligibility check is verified work during the closed week and active qualification at its Friday cutoff; precise time-window and identity-verification implementation must be completed and disclosed before activation.
- Proposed accounting week: Friday 00:00 UTC to the next Friday 00:00 UTC, with the completed period evaluated and its allocation announced on Friday. Each period is settled once, with an immutable eligibility snapshot and no double credit. If nobody qualifies, earmark any calculated community allocation separately until a later eligible settlement; never treat it as additional operator income or count it a second time. Rounding remainders remain earmarked for the community.
- Publish aggregate weekly realized fee revenue, documented deductions, net surplus, the 10% community allocation, eligible wallet count and settlement status, without disclosing private personal information. Distinguish Friday allocation from confirmed on-chain payment. The existing minimum payout is 0.5 PRL; small entitlements may accumulate before transfer under the approved settlement integration.
- The weekly distribution must also be included in the monthly DYNAMIC POOL FEE sustainability review. Fee reductions cannot assume this commitment is absent.

For a positive weekly net surplus S in grains and N qualifying recipients:

    W = floor(max(0, S) / 10)
    each = floor(W / N) if N > 0 else 0
    retained = max(0, S) - W

W is the community budget before per-wallet rounding; any undistributed part is earmarked for the community. The following examples refer to net pool proceeds after deductions, **not assumed block rewards**.

| Weekly net surplus | Community bonus (10%) | Remaining surplus (90%) |
|---:|---:|---:|
| 0 PRL | 0 PRL | 0 PRL |
| 100 PRL | 10 PRL | 90 PRL |
| 200 PRL | 20 PRL | 180 PRL |
| 1,000 PRL | 100 PRL | 900 PRL |

For example, 200 PRL of net surplus and 100 qualifying active miners yield 20 PRL for the community, or 0.2 PRL per eligible wallet before rounding. This is an illustration of the accounting rule, not a forecast of weekly profit.

**Status:** Public commitment published. The weekly bonus calculation, participant-level eligibility, isolated ledger, audit and payout integration are not yet deployed. No automatic Friday payment or accrual is claimed to be running. Existing reward policy remains unchanged. Prior economic scenario tables in Section 9 show balances before this new weekly surplus distribution and other expenses, not the operator's final profit.

## 12. Conclusion

FAIR PAY is a voluntary, explicitly redistributive alternative. It does not claim that a lower hashrate generates more work, that every miner earns more, or that its economics are universally superior. It aims to change how actual collective mining rewards are shared among verified eligible wallets while preserving a finder incentive. Its success depends on honest participation, economically sustainable operation, effective controls and real publicly observable results.

Constructive criticism of the assumptions, implementation and economics is welcome. Evidence of live performance must take priority over predictions.

**LAJKTO FAIR PAY | Unity is strength.**
