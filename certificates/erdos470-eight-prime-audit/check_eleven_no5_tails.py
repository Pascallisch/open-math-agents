"""Test multiplicities and size at the unique 5-free eleven-factor prefix."""

from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "erdos470-coprime-to-six"))
from check_distinct_range import prime_list
from check_factor_bound import integer_pairs


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    m = 49_766_871
    sigma = 99_532_800
    deficit = 2 * m - sigma
    excess = 6
    counts = Counter()
    for p in prime_list(8 * m // deficit):
        if p * deficit <= sigma:
            continue
        counts["first primes"] += 1
        for exponent in range(1, 5):
            prefix = m * p**exponent
            total = sigma * sum(p**i for i in range(exponent + 1))
            shortfall = 2 * prefix - total
            if exponent == 4:
                assert -shortfall != excess, (p, exponent)
                continue
            if shortfall <= 0 or excess % gcd(total, shortfall):
                continue
            if exponent == 3:
                last, remainder = divmod(total - excess, shortfall)
                assert remainder or last <= p, (p, exponent, last)
                counts["p^3 q"] += 1
                continue
            last = total // shortfall + 1
            if last > p:
                power = 4 - exponent
                final_sigma = total * sum(last**i for i in range(power + 1))
                assert final_sigma - 2 * prefix * last**power != excess, (p, last)
                counts["p q^3" if exponent == 1 else "p^2 q^2"] += 1
            if exponent == 2:
                lo = max(p, total // shortfall) + 1
                hi = (total + isqrt(total * (total + shortfall) - 1)) // shortfall
                if lo <= hi:
                    for q, r in integer_pairs(total, shortfall, lo, hi, excess):
                        raise AssertionError((p, q, r))
                    counts["p^2 q r"] += 1
    assert counts["first primes"] == 25_509
    bound = 2048 * m * sigma**4 // (27 * (deficit + excess)**4)
    assert bound == 458709844974870640345513765642
    print(dict(sorted(counts.items())))
    print("Floor of the uniform lower bound", bound)


if __name__ == "__main__":
    verify()
