"""Exact global threshold and an independent small positive control."""
from math import isqrt

B = 138
supports = []
onsets = []
hits = set()
for A in range(1, B + 1, 2):
    s = sum(d + (A // d if d * d != A else 0)
            for d in range(1, isqrt(A) + 1) if A % d == 0)
    if s > B:
        continue
    assert s < 2 * A
    if 3 * s <= 4 * A:
        continue
    supports.append((A, s))
    for p in range(3, (2 * A - 1) // (2 * A - s) + 1, 2):
        if A % p == 0 or any(p % d == 0 for d in range(3, isqrt(p) + 1, 2)):
            continue
        ell = p * s - 2 * A * (p - 1)
        assert ell > 0
        v = 1
        while ell * v < s:
            v *= p
        first_E, rem = divmod(p * (ell * v - s), p - 1)
        assert rem == 0
        onsets.append((A, s, p, v, s + first_E))
        while p * (ell * v - s) <= (B - s) * (p - 1):
            E, rem = divmod(p * (ell * v - s), p - 1)
            assert not rem
            hits.add((A * p * v, E + s))
            v *= p
assert len(supports) == 16
assert onsets == [(35, 48, 3, 27, 138), (45, 78, 7, 49, 330),
                  (63, 104, 5, 25, 474)]
assert hits == {(2835, 138)}
print("saturation supports", supports)
print("fresh-base onsets", onsets)
print("global bounded-excess hits", sorted(hits))

# Independent bounded-N control. Do not infer global coverage from this loop.
LIMIT = 100_000
S = [0] * (LIMIT + 1)
for d in range(1, LIMIT + 1, 2):
    for n in range(d, LIMIT + 1, 2 * d):
        S[n] += d
literal = set()
for n in range(1, LIMIT + 1, 2):
    E = S[n] - 2 * n
    if not 0 < E <= B:
        continue
    for d in range(1, isqrt(n) + 1, 2):
        if n % d:
            continue
        complements = (d,) if d == 1 else (d, n // d)
        if any(S[m] >= 2 * m for m in complements):
            literal.add((n, E))
            break
assert literal == hits
assert S[2835] == 5808 and S[945] == 1920
assert 945 % 9 == 945 % 21 == 0 and 9 + 21 == S[945] - 2 * 945
print("literal odd-divisor sieve through", LIMIT, sorted(literal))
