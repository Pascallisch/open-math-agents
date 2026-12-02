"""Exclude eleven prime factors with at most eight distinct primes."""

from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_no7 import RETAINED, eligible_excess, profile_limits, terminal
from check_nine_blocks import nextprime
from check_ten_compositions import compositions, visit


def eleven_factor_profile(blocks, m, sigma, remaining):
    return profile_limits(blocks, m, sigma, remaining, nextprime(blocks[-1][0]))


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # The 5-free family is squarefree. The 7-free certificate supplies 22 full
    # five-block prefixes. All other branches contain 3, 5 and 7.
    seeds = set(RETAINED)
    assert len(seeds) == 22
    for a, b, c in product((1, 2), range(1, 10), range(1, 10)):
        if a + b + c <= 11:
            seeds.add(((3, a), (5, b), (7, c)))

    stats = Counter()
    patterns = Counter()
    for blocks in sorted(seeds):
        m = prod(p**a for p, a in blocks)
        sigma = prod(sum(p**j for j in range(a + 1)) for p, a in blocks)
        remaining = 11 - sum(a for _, a in blocks)
        if not remaining:
            assert m < 10**21
            continue
        if sigma >= 2 * m:
            # A proper prefix of an eleven-factor odd weird number is deficient.
            continue
        for exponents in compositions(remaining):
            distinct = len(blocks) + len(exponents)
            if distinct <= 8:
                visit(blocks, m, sigma, exponents, stats, profile_for=eleven_factor_profile,
                      eligible=eligible_excess, terminal=terminal)
                patterns[distinct] += 1
    assert patterns == {4: 37, 5: 90, 6: 163, 7: 223, 8: 212}
    print("Verified seed and exponent lists by distinct prime count", dict(sorted(patterns.items())))
    print("Terminal checks", dict(sorted(stats.items())))


if __name__ == "__main__":
    verify()
