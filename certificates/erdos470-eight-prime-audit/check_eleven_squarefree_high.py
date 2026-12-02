"""Bound the fifth prime in the squarefree eleven-factor case containing 1155."""

from collections import Counter
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_ten_repeated import nextprime, primes_between
from check_ten_squarefree_prefix import CORE, visit

FANG_SIZE = 10**28
FANG_EXCESS = 10**14


def eligible(excess):
    return excess >= FANG_EXCESS and excess % 6 == 0 and gcd(excess // 6, 6) == 1


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stats = Counter()
    starts = 0
    max_size = 0
    # Every abundant squarefree completion has its fifth prime p below this bound.
    high = (2 * 7 * 1155 - 1) // (2 * 1155 - 2304)
    for p in primes_between(2297, high):
        first = [p]
        for _ in range(6):
            first.append(nextprime(first[-1]))
        if 2304 * prod(x + 1 for x in first) <= 2310 * prod(first):
            continue

        # Any first six primes are at least the indicated six in order. Moving
        # their surplus into the last prime increases the shifted product.
        k = prod(first[:6])
        j = prod(x + 1 for x in first[:6])
        denominator = 2310 * k - 2304 * j
        assert denominator > 0
        numerator = 1155 * 2304 * j * k
        assert numerator < FANG_SIZE * denominator
        max_size = max(max_size, (numerator - 1) // denominator)

        retained = []
        visit(CORE + ((p, 1),), 1155 * p, 2304 * (p + 1), 6, retained, stats,
              eligible=eligible, retain_ten_factor_prefix=False)
        assert not retained
        starts += 1
    print("First primes checked after the abundancy bound:", starts)
    print("Largest upper bound on n:", max_size)
    print("Interval checks:", dict(sorted(stats.items())))


if __name__ == "__main__":
    verify()
