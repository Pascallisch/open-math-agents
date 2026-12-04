"""Replay finite conductor, strip and rational-identity checks without bit shifts."""
import json
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


def reachability(terms, bound):
    reachable = bytearray(bound + 1)
    reachable[0] = 1
    for term in terms:
        if term <= bound:
            for x in range(bound, term - 1, -1):
                if reachable[x - term]:
                    reachable[x] = 1
    return reachable


def grid(p, q, height, top, highest_i=None):
    terms = set()
    for j in range(height + 1):
        x = q**j
        i = 0
        while x <= top and (highest_i is None or i <= highest_i):
            terms.add(x)
            x *= p
            i += 1
    return sorted(terms)


rows = json.loads(Path('direct-grid-conductors.json').read_text())
for row in rows:
    p, q, j, c, ds, top = (row[key] for key in
        ('p', 'q', 'height', 'conductor', 'digits', 'checked_top'))
    digit_set = reachability([q**k for k in range(j + 1)], max(ds))
    assert all(digit_set[v] and v % p == r for r, v in enumerate(ds))
    assert top == p * c + max(ds)
    attained = reachability(grid(p, q, j, top), top)
    assert attained[c:] == bytes([1]) * (top - c + 1)
    assert not attained[c - 1]
    print('conductor', p, q, j, c, top)

# Two complete q-bands at (3,5) and (5,3), with first band above seed threshold.
for p, q, a, b, j, c, top in [(3, 5, 8, 5, 2, 23, 20000),
                              (5, 3, 6, 7, 3, 23, 20000)]:
    base = p**a
    assert base >= 2 * (c + 1) * q**(j + 1)
    last = (b + 1) // (j + 1) - 1
    proof_end = base * sum(q**(i * (j + 1)) for i in range(last + 1))
    assert proof_end >= top
    reached = reachability(grid(p, q, b, top, a), top)
    assert reached[c:] == bytes([1]) * (top - c + 1)
    print('finite strip control', p, q, a, b, c, top, proof_end)

# Exact rational identity, independent of any assumption on N or its sigma.
cases = 0
for n, (p, q), a, b in product(range(1, 36, 2), [(3, 5), (3, 7), (5, 7)],
                                range(1, 7), range(1, 7)):
    if gcd(n, p * q) > 1:
        continue
    P, R = p**a, q**b
    x = P - Fraction(1, p)
    y = R - Fraction(1, q)
    alpha = (n * R + p) / x
    gamma = (n * P + q) / y
    gap = alpha * gamma - n**2
    right = ((n*p + Fraction(n*n, q))*P + (n*q + Fraction(n*n, p))*R
             + p*q - Fraction(n*n, p*q))
    assert gap > 0 and gap*x*y == right
    cases += 1
print('determinant identities', cases)
