"""Search for squarefree prefixes m (primes > 2730) with small positive d = 65m - 64*sigma(m).

rho = d/m = 65 - 64*prod(1+1/p).  Meet-in-the-middle on scaled logs:
fixed base = first B eligible primes, then any subset of the next 2H pool primes
(two halves of H), maximising sum log(1+1/p) subject to staying below log(65/64).
The best candidates are re-checked EXACTLY with integers (d > 0 and its size).

  python3 min_deficiency.py B H [TOP]
"""
import sys
from bisect import bisect_left
from decimal import Decimal, getcontext
from math import prod, log10
from sympy import nextprime

getcontext().prec = 80
SCALE = 2**120
def w(p): return int(((Decimal(p + 1) / Decimal(p)).ln()) * SCALE)
T = int((Decimal(65) / Decimal(64)).ln() * SCALE)

B, H = int(sys.argv[1]), int(sys.argv[2]); TOP = int(sys.argv[3]) if len(sys.argv) > 3 else 20
ps, p = [], 2730
while len(ps) < B + 2 * H:
    p = nextprime(p); ps.append(p)
base, pool = ps[:B], ps[B:]
left, right = pool[:H], pool[H:]
budget = T - sum(w(x) for x in base)
assert budget > 0

def sums(items):
    out = [(0, 0)]
    for i, x in enumerate(items):
        wx = w(x); out += [(s + wx, mask | (1 << i)) for s, mask in out]
    return out
L = sums(left); R = sorted(sums(right))
Rs = [s for s, _ in R]
best = []
for s, mask in L:
    j = bisect_left(Rs, budget - s) - 1      # largest right sum with s + r < budget
    if j >= 0:
        best.append((budget - s - Rs[j], mask, R[j][1]))
best.sort()
seen, results = set(), []
for gap, lm, rm in best[:TOP * 5]:
    chosen = base + [left[i] for i in range(H) if lm >> i & 1] + [right[i] for i in range(H) if rm >> i & 1]
    key = tuple(chosen)
    if key in seen: continue
    seen.add(key)
    m = prod(chosen); s = 64 * prod(x + 1 for x in chosen); d = 65 * m - s
    if d <= 0: continue          # rounding guard: exact check
    results.append((d / m if d < 10**300 else float('nan'), d, chosen, m, s))
    if len(results) >= TOP: break
results.sort(key=lambda r: r[1] / r[3])
print(f"base=first {B} eligible primes, pool={2*H} primes up to {ps[-1]}; exact d>0 checked")
for rho, d, chosen, m, s in results[:TOP]:
    print(f"omega={len(chosen)} log10(m)={log10(m):.2f} rho=d/m={d/m:.3e} log10(d)={log10(d):.2f} "
          f"next-prime scale s/d={s//d}  extra={[x for x in chosen if x not in base]}")
