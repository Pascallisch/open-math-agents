"""Brute-force control for sqfree_weird_search.c (validation only).

Lists every squarefree n <= N (even n allowed) that is weird and whose proper
prefixes p1, p1*p2, ... (primes increasing) are all deficient, by direct
subset-sum on the divisors.  Compare with `sqfree_weird_search K PLIM --even`.

  python3 brute_force_check.py N
"""
import sys
from itertools import combinations
from math import prod

N = int(sys.argv[1])
spf = list(range(N + 1))
for i in range(2, int(N ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j:
                spf[j] = i
found = []
for n in range(2, N + 1):
    pr, x, ok = [], n, True
    while x > 1:
        p = spf[x]; x //= p
        if x % p == 0: ok = False; break
        pr.append(p)
    if not ok: continue
    S = prod(p + 1 for p in pr)
    if S <= 2 * n: continue
    m, s, pref_ok = 1, 1, True
    for p in pr[:-1]:
        m *= p; s *= p + 1
        if s >= 2 * m: pref_ok = False; break
    if not pref_ok: continue
    E = S - 2 * n
    divs = [prod(c) for r in range(len(pr) + 1) for c in combinations(pr, r)]
    b, mask = 1, (1 << (E + 1)) - 1
    for d in divs:
        if d < n: b = (b | (b << d)) & mask
    if not (b >> E) & 1:
        found.append((n, pr, E))
for f in found: print("WEIRD", f)
print(f"N={N} squarefree prefix-deficient weird numbers found: {len(found)}")
