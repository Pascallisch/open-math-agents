"""Exact constants and finite model checks for the support distance argument."""
from fractions import Fraction
from itertools import combinations
from math import comb, prod

V = 3003 ** 2
Y = 2 * (V - 832)
d = Fraction(818, V ** 3)
z = 1 / (1 - d)
f = lambda p: Fraction(p, p - 1)
assert 1 < z < f(Y)
assert f(Y) ** 2 / f(V + 1) > z
assert 1 + Fraction(1, Y ** 2) > z
assert Y ** 2 * d / (1 - Y * d) < Fraction(1, 1000)
print("Constants pass inclusion, imbalance, one-swap and both prime recovery inequalities.")

# Exercise the same separation argument on a nontrivial attained finite cluster.
palette = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193]
level = prod(f(p) for p in palette[:3])
width = Fraction(1, 100000)
assert max(palette) ** 2 * width < 1 - width
assert f(max(palette)) ** 2 / f(min(palette)) > 1 / (1-width)
rows = []
for k in range(1, 7):
    for support in combinations(palette, k):
        if 1-width < level / prod(f(p) for p in support) <= 1:
            rows.append(frozenset(support))
assert len(rows) >= 2
for a, b in combinations(rows, 2):
    m, n = sorted((len(a-b), len(b-a)))
    assert m >= 2 and n < 2 * m
deletions = [s-{p} for s in rows for p in s]
assert all(not(a<=b or b<=a) for a,b in combinations(deletions,2))
assert sum(Fraction(len(s), comb(len(palette), len(s)-1)) for s in rows) <= 1
print("Finite cluster:", len(rows), "supports at ranks", sorted(set(map(len,rows))), "and", len(deletions), "incomparable one-deletions.")
