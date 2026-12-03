"""Exact prime-count lower bounds for five low odd excesses on a squared cofactor."""

from fractions import Fraction
from itertools import accumulate
from math import isqrt
from pathlib import Path
import json

root = Path(__file__).resolve().parent
rows = {5: (), 15: (13,), 23: (17,), 45: (19, 31, 43), 135: (109,)}


def v3(x):
    v = 0
    while x % 3 == 0:
        v += 1
        x //= 3
    return v


def primes(n):
    table = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if table[p]:
            table[p * p :: p] = bytes((n - p * p) // p + 1)
    return [p for p in range(11, n + 1, 2) if table[p]]


def prepare(E, maxk):
    classes = {(s, c): [] for s in (0, 1) for c in (0, 1)}
    for p in primes(12000):
        if (p <= E and p not in rows[E]) or p % 7 in (2, 4):
            continue
        classes[int(p % 3 == 1), int(p % 4 == 1)].append(p)
    assert min(map(len, classes.values())) >= maxk
    return {
        k: [
            Fraction(1),
            *accumulate(
                (Fraction(p * p + p + 1, p * p) for p in vals[:maxk]),
                lambda a, b: a * b,
            ),
        ]
        for k, vals in classes.items()
    }


def threshold(E, j, ps, maxk):
    special = v3(E) - j
    parity = int(E % 4 == 1)
    for k in range(special, maxk + 1):
        for x in range(special + 1):
            left = ps[1, 1][x] * ps[1, 0][special - x]
            for y in range((parity - x) % 2, k - special + 1, 2):
                bound = left * ps[0, 1][y] * ps[0, 0][k - special - y]
                if 7 * bound > 8:
                    return k, x, y
    raise ValueError("Increase the certified prime table.")


if __name__ == "__main__":
    result = {}
    for E in rows:
        ps = prepare(E, 170)
        result[E] = {j: threshold(E, j, ps, 170) for j in range(v3(E) + 1)}
    print(json.dumps(result, sort_keys=True))
