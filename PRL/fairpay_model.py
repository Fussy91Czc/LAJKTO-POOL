"""Independent public FAIR PAY arithmetic reference; no network or funds.

Run: python3 fairpay_model.py
All inputs are abstract integer grains or illustrative hashrate shares.
No example asserts an actual Pearl block subsidy.
"""
from fractions import Fraction


def allocation(reward_grains, eligible_wallets, finder):
    if type(reward_grains) is not int or not 0 < reward_grains <= 2**63 - 1:
        raise ValueError("reward must be positive integer grains")
    wallets = tuple(eligible_wallets)
    if not isinstance(finder, str) or not finder:
        raise ValueError("finder required")
    if any(not isinstance(w, str) or not w for w in wallets):
        raise ValueError("invalid wallet")
    if len(set(wallets)) != len(wallets):
        raise ValueError("duplicate eligible wallet")
    fee = reward_grains * 750 // 10000
    bonus = reward_grains * 1000 // 10000
    equal_budget = reward_grains * 8250 // 10000
    each = equal_budget // len(wallets) if wallets else 0
    amounts = {w: each for w in wallets}
    amounts[finder] = amounts.get(finder, 0) + bonus
    reserve = reward_grains - fee - sum(amounts.values())
    assert reserve >= 0
    return fee, amounts, reserve


def expected_shares(rate, total_rate, eligible_count, eligible=True, prop_fee=Fraction(75, 1000)):
    if total_rate <= 0 or not 0 <= rate <= total_rate:
        raise ValueError("invalid rate")
    if eligible and eligible_count <= 0:
        raise ValueError("eligible count required")
    if not 0 <= prop_fee <= 1:
        raise ValueError("invalid fee")
    p = Fraction(rate, total_rate)
    equal = Fraction(825, 1000 * eligible_count) if eligible else Fraction(0)
    return equal + Fraction(1, 10) * p, (1 - prop_fee) * p


def check():
    count = 0
    for n in (0, 1, 2, 5, 10, 25, 100):
        wallets = [f"example-{i}" for i in range(n)]
        for finder in ([wallets[0], "outside"] if wallets else ["outside"]):
            for reward in (1, 2, 7, 99, 100, 101, 10000, 10001, 2**63 - 1):
                fee, amounts, reserve = allocation(reward, wallets, finder)
                assert fee + sum(amounts.values()) + reserve == reward
                assert fee == reward * 750 // 10000
                bonus = reward * 1000 // 10000
                equal = reward * 8250 // 10000 // n if n else 0
                assert amounts[finder] == bonus + (equal if finder in wallets else 0)
                assert reserve == reward - fee - bonus - n * equal
                count += 1
    small, small_prop = expected_shares(15, 245, 10)
    large, large_prop = expected_shares(110, 245, 10)
    assert 9 * small + large == Fraction(925, 1000)
    assert 9 * small_prop + large_prop == Fraction(925, 1000)
    assert small > small_prop and large < large_prop
    assert expected_shares(15, 150, 10)[0] == expected_shares(15, 150, 10)[1]
    print(f"{count} integer allocation checks passed.")
    for rate, fair, prop in ((15, small, small_prop), (110, large, large_prop)):
        print(f"{rate} TH/s: FAIR PAY {float(fair*100):.5f}%; PROP (7.5%) {float(prop*100):.5f}%")
    print("Combined expected miner share: 92.5% in both models.")


if __name__ == "__main__":
    check()
