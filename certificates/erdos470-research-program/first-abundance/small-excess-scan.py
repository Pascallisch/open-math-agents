#!/usr/bin/env python3
"""Exhaustively scan odd strictly primitive abundant N <= optional bound."""
from array import array
import sys

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
sigma = array('Q', [0]) * (limit + 1)
for d in range(1, limit + 1, 2):
    for n in range(d, limit + 1, 2 * d):
        sigma[n] += d

count = small = 0
best = None
for n in range(3, limit + 1, 2):
    excess = sigma[n] - 2 * n
    if excess <= 0:
        continue
    remaining, primes, p = n, [], 3
    while p * p <= remaining:
        if remaining % p == 0:
            primes.append(p)
            while remaining % p == 0:
                remaining //= p
        p += 2
    if remaining > 1:
        primes.append(remaining)
    if not all(sigma[n // p] < 2 * (n // p) for p in primes):
        continue
    count += 1
    if excess < 2 * primes[0]:
        small += 1
        print('small-excess case:', n, excess, primes)
    if best is None or excess < best[0]:
        best = (excess, n, primes)
print('limit', limit, 'first crossings', count, 'with E < 2 min prime', small,
      'minimum (E,N,primes)', best)
