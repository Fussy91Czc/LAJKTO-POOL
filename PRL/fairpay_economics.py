"""Public FAIR PAY economic scenario model, v1.1.0.
No network, wallet, mining, or payment operations. Python 3 standard library.
Reference inputs match economic_snapshot.json. All currency/energy inputs are
illustrative. This model predicts expectations, not actual payouts.
Run: python3 fairpay_economics.py
Example: python3 fairpay_economics.py --miners 50000 --average-th 40 --miner-th 15
"""
from fractions import Fraction as F
import argparse
import json
import math

NETWORK_TH = 98_160_000
BLOCKS_DAY = 443
EMISSION_DAY = 943_945
DAYS = 30
FEE = F(75, 1000)
EQUAL = F(825, 1000)
FINDER = F(1, 10)
PROP_FEE = F(1, 100)


def daily_fund(pool_th):
    return 0 if pool_th < 5_000 else 10 if pool_th > 100_000 else 5 if pool_th >= 50_000 else 3


def performance_bonus(miner_th, pool_th):
    if pool_th > 500_000:
        return F(0)
    return F(1, 10) if miner_th > 500 else F(1, 20) if miner_th > 80 else F(0)


def scenario(n, average_th, miner_th, *, network_th=NETWORK_TH,
             blocks_day=BLOCKS_DAY, emission_day=EMISSION_DAY, days=DAYS,
             price_czk=37, watts=100, electric_czk=5):
    """Assumes all n wallets continuously qualify. Average includes focal wallet.
    Promotions are output as a distinct, hypothetical fully funded scenario.
    Operator gross revenue is fee revenue only; aggregate performance cost
    requires the actual hashrate composition, not just its average.
    """
    average_th, miner_th = F(average_th), F(miner_th)
    network_th, blocks_day, emission_day, days = map(F, (network_th, blocks_day, emission_day, days))
    if type(n) is not int or n < 1 or miner_th < 15 or average_th < 15:
        raise ValueError("positive qualified population required")
    if n == 1 and average_th != miner_th or n*average_th-miner_th < (n-1)*15:
        raise ValueError("infeasible qualified population")
    H = n * average_th
    if not 0 < H <= network_th or min(blocks_day, emission_day, days) <= 0:
        raise ValueError("invalid network/period")
    price_czk, watts, electric_czk = map(F, (price_czk, watts, electric_czk))
    if min(price_czk, watts, electric_czk) < 0:
        raise ValueError("negative price or power")
    reward = emission_day / blocks_day
    lam = days * blocks_day * H / network_th
    work_yield = days * emission_day / network_th
    equal = work_yield * EQUAL * average_th
    finder = work_yield * FINDER * miner_th
    shared = days * daily_fund(H) / n
    individual = days * performance_bonus(miner_th, H)
    conventional = work_yield * (1 - PROP_FEE) * miner_th
    operating_fee = work_yield * FEE * H
    common_cost = days * daily_fund(H)
    power_cost = watts / 1000 * 24 * days * electric_czk
    personal_lam = days * blocks_day * miner_th / network_th
    return dict(pool_th=H, reference_mean_reward_prl=reward,
                expected_pool_blocks=lam,
                probability_pool_at_least_one=-math.expm1(-float(lam)),
                probability_miner_at_least_one=-math.expm1(-float(personal_lam)),
                equal_per_reference_block=EQUAL*reward/n,
                equal_expected=equal, finder_expected=finder,
                fairpay_expected=equal+finder,
                common_bonus_if_funded=shared, performance_bonus_if_funded=individual,
                fairpay_with_promotions=equal+finder+shared+individual,
                proportional_expected=conventional, operator_fee_expected=operating_fee,
                common_fund_cost=common_cost,
                fee_less_common_before_performance_and_operating_costs=operating_fee-common_cost,
                electricity_cost_czk=power_cost,
                fairpay_net_electricity_czk=(equal+finder)*price_czk-power_cost,
                fairpay_promotional_net_electricity_czk=(equal+finder+shared+individual)*price_czk-power_cost,
                equal_only_at_expected_pool_count_czk=(equal+shared+individual)*price_czk-power_cost,
                proportional_net_electricity_czk=conventional*price_czk-power_cost)


def homogeneous_stress(miner_th, *, cap_th=500_000, yield_factor=F(1)):
    """Composition of identical wallets just below or at the performance cap."""
    miner_th, yield_factor = F(miner_th), F(yield_factor)
    n = int(F(cap_th) // miner_th)
    if n < 1 or miner_th < 15 or yield_factor < 0:
        raise ValueError("invalid stress scenario")
    s = scenario(n, miner_th, miner_th)
    fees = s["operator_fee_expected"] * yield_factor
    individual_cost = n * s["performance_bonus_if_funded"]
    return dict(n=n, pool_th=s["pool_th"], fees=fees,
                individual_cost=individual_cost, common_cost=s["common_fund_cost"],
                remainder=fees-individual_cost-s["common_fund_cost"])


def check():
    assert EQUAL + FINDER + FEE == 1
    assert [daily_fund(x) for x in (0,1000,4999,5000,5001,49999,50000,100000,100001,1000000)] == [0,0,0,3,3,3,5,5,10,10]
    assert [performance_bonus(x,500000) for x in (80,81,500,501,1000)] == [0,F(1,20),F(1,20),F(1,10),F(1,10)]
    assert performance_bonus(1000,500001) == 0
    a = scenario(10,15,15)
    b = scenario(50000,15,15)
    assert a["fairpay_expected"] == b["fairpay_expected"]
    assert a["expected_pool_blocks"] * 5000 == b["expected_pool_blocks"]
    assert b["common_bonus_if_funded"] == F(3,500)
    s = scenario(50000,40,15)
    assert s["equal_expected"] == F(30*EMISSION_DAY,NETWORK_TH)*EQUAL*40
    assert s["equal_per_reference_block"] == F(EMISSION_DAY,BLOCKS_DAY)*EQUAL/50000
    assert s["operator_fee_expected"] == F(30*EMISSION_DAY*2_000_000,NETWORK_TH)*FEE
    assert abs(float(s["fairpay_with_promotions"])-9.958965311735941)<1e-10
    assert s["electricity_cost_czk"] == 360
    assert s["equal_only_at_expected_pool_count_czk"] < 0 < s["fairpay_promotional_net_electricity_czk"]
    assert homogeneous_stress(85)["remainder"] > 0
    assert homogeneous_stress(85,yield_factor=F(3,4))["remainder"] < 0
    try:
        scenario(50000,15,60)
    except ValueError:
        pass
    else:
        raise AssertionError("impossible population accepted")
    print("Economic model checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--miners",type=int,default=50000)
    parser.add_argument("--average-th",default="40")
    parser.add_argument("--miner-th",default="15")
    parser.add_argument("--network-eh",default="98.16")
    parser.add_argument("--emission-day",default="943945")
    parser.add_argument("--blocks-day",default="443")
    parser.add_argument("--days",type=int,default=30)
    parser.add_argument("--price-czk",default="37")
    parser.add_argument("--watts",default="100")
    parser.add_argument("--electric-czk",default="5")
    args = parser.parse_args()
    check()
    result = scenario(args.miners,F(args.average_th),F(args.miner_th),
                      network_th=F(args.network_eh)*1_000_000,
                      emission_day=F(args.emission_day),blocks_day=F(args.blocks_day),
                      days=args.days,price_czk=F(args.price_czk),watts=F(args.watts),
                      electric_czk=F(args.electric_czk))
    print(json.dumps({key:float(v) if isinstance(v,F) else v for key,v in result.items()},indent=2))
