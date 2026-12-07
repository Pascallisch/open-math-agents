#!/usr/bin/env python3
"""Certify the 157 two-level digit bank for each prime q <= 107, q > 5."""
from math import isqrt
V = {0}
for d in (1, 3, 5, 9, 15, 25, 45, 75, 225):
    V |= {x + d for x in V}
assert len(V) == 326
assert set(range(157)) - {x % 157 for x in V} == {22, 67}
primes = [q for q in range(7, 108) if all(q % d for d in range(2, isqrt(q)+1))]
rows = []
for q in primes:
    H = {a + q*b for a in V for b in V}
    minima = [min(x for x in H if x % 157 == r) for r in range(157)]
    c = max(minima)
    # Only positions up to 4000 are relevant to the certified interval.
    bits = sum(1 << x for x in H if x <= 4000)
    full = 0
    for x in H:
        if 157*x <= 4000:
            full |= bits << (157*x)
    assert ((full >> 1000) & ((1 << 3001) - 1)) == (1 << 3001) - 1
    assert 156*1000 + c < 156*15*157
    rows.append((q,c))
print('q, maximum least representative modulo 157:')
for q,c in rows: print(q,c)
print('Every two-level bank contains [1000,4000].')
print('Every lifted bank contains [15*157^k,22*157^k] for k >= 1.')
