"""Bound one seed exponent for all three-prime completions by the first limiting crossing."""

from fractions import Fraction
from math import gcd, isqrt
import json

NUM, DEN = 488061, 244036
B = 169 * 361


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def good(p):
    return (
        p > 19
        and p % 3 == 1
        and gcd(2 * 3969 * B * p, 183 * 381 * (p + 1)) in (1, 2, 3, 6, 9, 18)
        and prime(p)
    )


def main():
    bounds = [0, 0, 0]
    turns = [None] * 3

    def add(i, value, record):
        if value > bounds[i]:
            bounds[i] = value
            turns[i] = record

    # If even the first limiting index is too small, three prime factors cannot cross.
    root = 20
    while NUM * (root + 1) ** 3 > 2 * DEN * root**3:
        root += 1
    for r in range(21, root):
        if not good(r):
            continue
        n = NUM * (r + 1)
        d = DEN * r
        gap = 2 * d - n
        assert gap != 0
        if gap < 0:
            add(0, d, [r])
            continue
        pmax = (n + isqrt(2 * d * n)) // gap
        if pmax <= r:
            continue
        # Crossing at the second prime. Equality is impossible by the factor 7.
        pbefore = min(pmax, (n - 1) // gap)
        if pbefore > r:
            add(1, d * pbefore, [r, pbefore])
        lo = max(r + 1, n // gap + 1)
        # Powers don't occur in the triple, so a base must be a fresh eligible prime.
        while lo <= pmax and not good(lo):
            lo += 1
        if lo > pmax:
            continue
        for p in (lo, pmax):
            # The convex rational relaxation attains its maximum on the endpoints.
            upper = Fraction(d * p * n * (p + 1), gap * p - n)
            add(2, upper.numerator // upper.denominator, [r, p])
    D = max(bounds)

    def axis(t):
        e = 0
        while t ** (e + 2) < 7 * D:
            e += 1
        return e

    a, b = axis(3), axis(7)
    assert 3 ** (a + 1) < 7 * D <= 3 ** (a + 2) and 7 ** (b + 1) < 7 * D <= 7 ** (b + 2)
    print(
        json.dumps(
            dict(
                last_r=root - 1,
                denominator_bounds=bounds,
                extremal_relaxations=turns,
                a_max=a,
                b_max=b,
            ),
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
