"""Exact signed endpoint and elementary constant checks for the rank-r gap."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def variance(row):
    mean = Q(sum(row), len(row))
    return sum((v - mean)**2 for v in row) / len(row)


def geometric(p, e):
    return (p**(e + 1) - 1) // (p - 1)


def check_values(offsets, exponents, u):
    r = len(offsets)
    w = max(offsets)
    primes = [u + j for j in offsets]
    f = prod(p**e for p, e in zip(primes, exponents))
    g = prod(geometric(p, e) for p, e in zip(primes, exponents))
    affine = sum(primes) + exponents.count(1) + comb(r, 2)
    lower = Q((w + 1)**2, 1000*(u + w))
    upper = Q(2*r*(w + 1)**2, u)
    for eta in (-1, 1):
        normalized = affine - Q(r*r*(g - eta), g - f)
        assert lower < normalized < upper
    return 2


vals = [(bits, variance([2*i + b for i, b in enumerate(bits)]))
        for bits in product((0, 1), repeat=3)]
assert vals[0][1] == Q(8, 3)
assert min(v for bits, v in vals if sum(bits)) == Q(14, 9)
assert min(variance([x + b for x, b in zip((0, 2, 6, 8), bits)])
           for bits in product((0, 1), repeat=4)) == Q(29, 4)

for r in range(3, 101):
    u = 32*r**3
    assert Q(r*r, 12*(u - 1)) + Q(2*r + 1, u) < Q(1, 100)
    assert Q(u, u + Q(u, 20) + 1) > Q(19, 20)
    threshold = Q(r*r, 12) + Q(101, 100)
    assert Q(99, 100) * Q(u*u, 1600*r) > threshold
    assert Q(64, 100)*r**5 > Q(101, 400)*r**4 + threshold
    t = Q(u, r)
    assert Q(21, 20)**2 * (1 + 1/t) / (1 - Q(21, 80)/t**2) < Q(111, 100)
    if r >= 6:
        physical_variance = Q((r - 1)*(3*r - 5), 4)
        pair_bound = sum((r - s)*(3*s - 2)**2 for s in range(1, r)) / Q(r*r)
        assert pair_bound == physical_variance
        assert Q(19, 20)*physical_variance > threshold + Q(111, 400)*r*r
    if r >= 4:
        lower_v = sum((r - s)*(2*s - 1)**2 for s in range(1, r)) / Q(r*r)
        assert lower_v == Q((r - 1)*(2*r*r - 2*r - 1), 6*r)
        assert lower_v >= Q(r*r, 6)
        assert Q(99*19, 100*20) * lower_v > threshold
    else:
        for bits, var in vals:
            threshold = Q(r - sum(bits), r) + Q(r*r, 12) + Q(1, 100)
            assert Q(99*19, 100*20) * Q(u - 1, u)**2 * var > threshold

checks = 0
for r in (3, 4):
    u = 32*r**3 + 1
    for shifts in combinations(range(2, 10, 2), r - 1):
        offsets = (0,) + shifts
        for exponents in product(range(1, 5), repeat=r):
            checks += check_values(offsets, exponents, u)

for r in range(3, 13):
    u = 32*r**3 + 1
    for stretch in (2, 24, u - 1, 2*u, 100*u):
        for exponents in ([1]*r, [2]*r, [3]*r, list(range(1, r + 1)),
                          [2 if i % 3 else 53 for i in range(r)]):
            checks += check_values([k*stretch for k in range(r)], exponents, u)

print("Exact signed endpoint comparisons:", checks)
print("Exact small-spread and variance-constant checks for ranks 3 through 100.")
print("Minimum compressed three-prime variance with a singleton: 14/9.")
