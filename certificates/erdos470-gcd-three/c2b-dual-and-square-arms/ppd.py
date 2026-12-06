# {P1,P2,D} arm of the exactly-three-even, two-large-output family.
# Pure blocks at small bases are prime repunits l_i = R_{m_i}(q_i) (small-base Nagell-Ljunggren); the dual block (p,m)
# needs ord_{l1}(p) = ord_{l2}(p) = m odd prime and R_m(p) = l1^a l2^b exactly.
# Scope: bases q_i, p <= 15991, l_i in (313, 10^30].
import time
from sympy import isprime, primerange, factorint, n_order
LIM = 10**30; PB = 15991
R = lambda p, m: (p**m - 1)//(p - 1)
P = list(primerange(3, PB + 1))
pure = []
for q in P:
    for m in primerange(3, 200):
        v = R(q, m)
        if v > LIM: break
        if v > 313 and isprime(v): pure.append((v, q, m))
print('pure prime repunits in scope:', len(pure))
t0 = time.time(); T = {}
for (l, q, m) in pure:
    f = factorint(l - 1); odd = [r for r in f if r > 2]
    if not odd: T[l] = {}; continue
    d = {}
    for p in P:
        if p == q or p % l == 0 or p % l == 1: continue
        o = n_order(p, l)
        if o > 2 and o in f and isprime(o): d[p] = o
    T[l] = d
print('order tables built in %.0fs' % (time.time() - t0))
base_of = {l: q for (l, q, m) in pure}
cand = 0; sols = []
ls = sorted(T)
for i, l1 in enumerate(ls):
    d1 = T[l1]
    if not d1: continue
    for l2 in ls[i+1:]:
        if base_of[l2] == base_of[l1]: continue
        d2 = T[l2]
        for p, m in d1.items():
            if d2.get(p) == m and p not in (base_of[l1], base_of[l2]):
                cand += 1
                v = R(p, m)
                for l in (l1, l2):
                    while v % l == 0: v //= l
                if v == 1: sols.append((l1, l2, p, m))
print('dual candidates (common base and common odd prime order):', cand)
print('exact R_m(p) = l1^a l2^b solutions:', sols)
