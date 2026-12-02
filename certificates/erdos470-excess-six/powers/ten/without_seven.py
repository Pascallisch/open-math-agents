"""Check every ten-prime cofactor missing 7 in the repeated-3, excess-six family."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from audit import exponents, fixed
from search import unknown


def upper_ratio(core, exclude):
    """Use the smallest separately admissible remaining primes in each residue class."""
    product = prod(core)
    sigma = prod(p + 1 for p in core)
    eligible = [p for p in range(max((5, *core)) + 1, 500)
                if p not in exclude and all(p % i for i in range(2, isqrt(p)+1))
                and gcd(product*p, sigma*(p+1)) == 1]
    chosen = list(core)
    if all(p % 3 != 2 for p in core):
        chosen.append(next(p for p in eligible if p % 9 == 2))
    chosen.extend([p for p in eligible if p % 3 == 1][:10-len(chosen)])
    assert len(chosen) == 10
    ratio = prod(Fraction(p+1, p) for p in chosen)
    assert 3 * ratio < 4
    print("prefix", core, "excluded", sorted(exclude), "upper", ratio)


def check(prefix):
    m = prod(prefix)
    sigma = prod(p+1 for p in prefix)
    left = 10-len(prefix)
    free = Counter()
    unknown(m, sigma, prefix[-1], left, free)
    assert free['integral last'] == free['integral pairs'] == 0
    bound = exponents(m, sigma, prefix[-1], left)
    fixed_counts = Counter()
    x = 9
    while x <= bound:
        s = ((3*x-1)//2) * sigma
        if gcd(m, s) == 1:
            fixed(x*m, s, prefix[-1], left, fixed_counts)
        x *= 3
    print("prefix", prefix, "free states", sum(free.values()), "X bound", bound,
          "fixed nodes", sum(v for k,v in fixed_counts.items() if isinstance(k,tuple)),
          "direct tests", fixed_counts['direct tests'],
          "product tests", fixed_counts['product tests'], flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    upper_ratio((), {7,13})
    upper_ratio((), {7,11,19})
    upper_ratio((), {7,11,37})
    upper_ratio((11,13), {19,31})
    upper_ratio((11,13,31), set())
    upper_ratio((11,13,19), {31,61})
    for prefix in [(11,13,19,61), (11,13,19,31)]:
        check(prefix)
