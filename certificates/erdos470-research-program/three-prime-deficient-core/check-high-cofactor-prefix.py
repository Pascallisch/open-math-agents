"""Test the high-cofactor prefix identities and the double-square residue."""
from fractions import Fraction
from math import isqrt
from itertools import combinations, product


def geometric(p, a):
    return (p ** (a + 1) - 1) // (p - 1)


primes = [p for p in range(5, 6000, 2) if all(p % d for d in range(3, isqrt(p) + 1, 2))]
hits = []
count = 0
for p, q in combinations(primes, 2):
    t = (p * q) ** 2
    proper = geometric(p, 2) * geometric(q, 2) - t
    quot, rem = divmod(t - 1, proper)
    if not rem:
        hits.append((p, q, quot))
    count += 1
print('double-square equality comparisons with 5 <= p < q < 6000', count)
print('integral (t-1)/s(t) pairs', hits)

count = 0
for p, q in combinations(primes[:22], 2):
    for a, b, lam in product((1, 2, 3), (1, 2, 3), (2, 5, 8, 11)):
        u, v = geometric(p, a - 1), geometric(q, b - 1)
        x, y = p - lam - 1, q - lam - 1
        t = p**a * q**b
        j = lam * (lam + 1) - x * y
        assert (lam + 1) * t - lam * geometric(p, a) * geometric(q, b) - 1 == -j * u * v + x * u + y * v
        count += 1
print('exact general two-power identities', count)

count = 0
for i in range(1, 10000):
    ratio = 1 + Fraction(i, 10000)
    assert Fraction(2, 3) / ratio + ratio - Fraction(1, 3) < 2
    count += 1
print('strict deficiency-three ratio comparisons', count)
