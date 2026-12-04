"""Independently verify the printed rank bounds by deleting incompatible vertices."""

import sys
from functools import lru_cache
from fractions import Fraction
from math import prod
from pathlib import Path


def primes_from(start):
    sieve = [True] * 601
    for d in range(2, 25):
        for n in range(d*d, 601, d):
            sieve[n] = False
    return [p for p in range(start, 601) if sieve[p]]


def check(v, sigma_v, minimum, ell, capacity, first_open, receipts):
    primes = primes_from(minimum)
    front = primes[:18]
    weights = [Fraction(p+1, p) for p in front]
    costs = [sum((p+1) % (ell**a) == 0 for a in range(1,8)) for p in front]
    conflicts = [sum(1 << j for j, s in enumerate(front)
                     if i != j and ((r+1) % s == 0 or (s+1) % r == 0))
                 for i, r in enumerate(front)]

    @lru_cache(None)
    def optimal(mask, count, budget):
        if count == 0:
            return Fraction(1)
        if mask.bit_count() < count:
            return Fraction(0)
        i = mask.bit_length() - 1
        others = mask ^ (1 << i)
        value = optimal(others, count, budget)
        if costs[i] <= budget:
            value = max(value, weights[i]*optimal(others & ~conflicts[i], count-1,
                                                 budget-costs[i]))
        return value

    for k in range(1, first_open + 1):
        upper = max(optimal((1 << 18)-1, j, capacity) *
                    Fraction(prod(p+1 for p in primes[18:18+k-j]), prod(primes[18:18+k-j]))
                    for j in range(min(18, k)+1))
        lowest_t = max(prod(primes[:k]), v*(2*v+1) + v+1)
        target = Fraction(2*v, sigma_v) - Fraction(2*v*v, sigma_v*lowest_t)
        reported_upper, reported_target = receipts[v,k]
        assert (upper, target) == (reported_upper, reported_target)
        assert (upper < target) == (k < first_open)

    # All exponents: independently use the Euler factors p/(p−1).
    min_full = 7 if v == 5 else 12
    for k in range(1, min_full+1):
        ceiling = prod((Fraction(p, p-1) for p in primes[:k]), start=Fraction(1))
        floor_t = max(prod(primes[:k]), v*(2*v+1) + v+1)
        target = Fraction(2*v*(floor_t-v), sigma_v*floor_t)
        assert (ceiling < target) == (k < min_full)
    print(v, 'minimum distinct primes', min_full, 'squarefree minimum', first_open)


if __name__ == '__main__':
    rows = {}
    for line in Path(sys.argv[1]).read_text().splitlines():
        if line.startswith('first_unexcluded'):
            continue
        v, k, upper, lower, _ = line.split()
        rows[int(v), int(k)] = Fraction(upper), Fraction(lower)
    check(5, 6, 7, 5, 1, 14, rows)
    check(9, 13, 19, 3, 2, 21, rows)
