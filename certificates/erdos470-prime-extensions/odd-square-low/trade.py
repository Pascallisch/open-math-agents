"""Count required high exponents at excess 135 by maximizing an exact relaxed prime product."""

from fractions import Fraction
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
from runpy import run_path
import json

here = Path(__file__).resolve().parent
primes = run_path(str(here / "bounds.py"))["primes"]
SIZE = 100
allowed = [p for p in primes(12000) if p == 109 or p > 135]
groups = [[], [], []]
for p in allowed:
    cls = 2 if p % 7 in (2, 4) else int(p % 3 == 1)
    groups[cls].append(p)
assert min(map(len, groups)) >= SIZE


def products(values):
    return [Fraction(1), *accumulate(values, lambda a, b: a * b)]


sat = [products(Fraction(p, p - 1) for p in ps[:SIZE]) for ps in groups]
squared = [products(Fraction(p * p + p + 1, p * p) for p in ps[:SIZE]) for ps in groups]
global_max = products(Fraction(p, p - 1) for p in allowed[:SIZE])


@lru_cache(maxsize=None)
def block(cls, v, z):
    return sat[cls][v] * squared[cls][v + z] / squared[cls][v]


def possible(k, cap, budget):
    if 7 * global_max[k] <= 8:
        return False
    v = min(k, cap)
    for v0 in range(v + 1):
        for v1 in range(v - v0 + 1):
            v2 = v - v0 - v1
            for z1 in range(min(budget, k - v) + 1):
                z0 = k - v - z1
                index = block(0, v0, z0) * block(1, v1, z1) * block(2, v2, 0)
                if 7 * index > 8:
                    return True
    return False


def minimum(cap, budget):
    lo, hi = 0, SIZE
    assert not possible(lo, cap, budget) and possible(hi, cap, budget)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if possible(mid, cap, budget):
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    print(
        "all exponent choices", next(k for k, v in enumerate(global_max) if 7 * v > 8)
    )
    print(
        json.dumps(
            {j: {u: minimum(u, 3 - j) for u in (0, 1, 2, 3, 5, 10)} for j in range(4)}
        )
    )
