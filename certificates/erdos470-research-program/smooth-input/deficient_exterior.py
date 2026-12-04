"""Enumerate all odd 31-smooth cores with one exterior prime power and deficiency 1..37."""
from functools import lru_cache
from fractions import Fraction
from math import isqrt, prod
from collections import Counter

SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
LIMIT = 37
visits = Counter()
hits = []

@lru_cache(None)
def prime(n):
    return n >= 37 and n % 2 and all(n % d for d in range(3, isqrt(n) + 1, 2))

def possible(h, s, top, q, leaf):
    # At exponent b the deficiency divided by the core lies between
    # 2q^b - top*F_b and 2q^b - (s/h)*F_b, F_b=1+...+q^b.
    u, v = top.numerator, top.denominator
    power, series, exponent = q, q + 1, 1
    slope = 2 * v * (q - 1) - u * q
    while True:
        hi = 2 * h * power - s * series
        if hi <= 0:
            return False
        low = (2 * v * power - u * series) * h
        if low <= LIMIT * v:
            if not leaf:
                return True
            if hi <= LIMIT:
                hits.append((h * power, hi, h, q, exponent))
        elif slope >= 0:
            return False
        power *= q
        series = series * q + 1
        exponent += 1

def census(h, s, top, axes, lower=37, upper=None):
    visits['boxes'] += 1
    d = 2 * h - s
    if d <= 0:
        return
    # A positive final deficiency requires even the first exponent to be deficient.
    lower = max(lower, s // d + 1)
    if top < 2:
        # A final deficiency <= LIMIT gives (2-top)*q < 2+LIMIT/h.
        a, b = top.numerator, top.denominator
        cap = ((2 * h + LIMIT) * b - 1) // (h * (2 * b - a))
        upper = cap if upper is None else min(upper, cap)
    if upper is not None:
        if lower > upper:
            return
        if not axes or upper - lower < 18:
            feasible = False
            for q in range(lower | 1, upper + 1, 2):
                if prime(q) and possible(h, s, top, q, not axes):
                    feasible = True
                    break
            if not feasible:
                return
    assert axes
    power, p = min(axes)
    rest = tuple(x for x in axes if x[1] != p)
    block = (power - 1) // (p - 1)
    other_sigma = s // block
    # Partition into this exponent, its successor and the remaining infinite tail.
    census(h, s, top * Fraction(power - 1, power), rest, lower, upper)
    block = block * p + 1
    census(h * p, other_sigma * block, top * Fraction(power * p - 1, power * p), rest, lower, upper)
    census(h * p * p, other_sigma * (p * block + 1), top, rest + ((power * p * p, p),), lower, upper)

if __name__ == '__main__':
    census(1, 1, prod(Fraction(p,p-1) for p in SMALL), tuple((p,p) for p in SMALL))
    print('boxes', visits['boxes'])
    for row in sorted(hits):
        print(*row)
