"""Exclude small penultimate deficiencies using modular squares, then exact divisors."""

from collections import Counter
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_penultimate import M, SIGMA, SMALL_PRIME, examine


def discriminant(a, z):
    middle = z * (a + 1) - a
    return middle**2 - 4 * a * z**2


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions for the factor and primality certificates")
    # An exact control where both the deficiency and the terminal quotient work.
    a, z, q, r, s, h = 83, 58, 5, 7, 23, 121
    assert h == a*q*r - z*(q+1)*(r+1)
    assert h*s == z*(q+1)*(r+1) - 1
    assert discriminant(a, z) % h == (a*z*(q-r))**2 % h == 42

    limit = 512
    squares = {h: {x*x % h for x in range(h)} for h in range(1, limit+1, 2)}
    stats = Counter()
    pairs = []
    for p in range(105_667, 159_938):
        if not SMALL_PRIME[p]:
            continue
        a, z = M*p//3, SIGMA*(p+1)//6
        if gcd(a, z) != 1:
            continue
        stats["first primes"] += 1
        delta = discriminant(a, z)
        for h, residues in squares.items():
            if gcd(h, a*z) != 1:
                continue
            stats["coprime"] += 1
            if gcd(h+1, a) != 1:
                continue
            stats["successor coprime"] += 1
            if delta % h not in residues:
                continue
            examine(p, h, stats, pairs)
    assert stats == {"first primes": 2821, "coprime": 256774, "successor coprime": 145146,
                     "factorizations": 71141, "divisors": 756546}
    fixed = M//3
    assert all(gcd(h, 30*fixed) != 1 or gcd(h+1, fixed) != 1 for h in range(513, 523))
    assert all(rem != 0 for _, _, _, _, rem in pairs), pairs
    print(dict(sorted(stats.items())))
    print("Prime middle pairs surviving the modular tests:", pairs)


if __name__ == "__main__":
    verify()
