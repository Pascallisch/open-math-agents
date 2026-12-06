# Test precise "useful core" extraction claims on all primitive odd abundant N <= LIM.
# For each N (E = sigma(N) - 2N > 0, every proper divisor deficient), over proper divisors H | N with sigma(H) | sigma(N):
#   C1: some such H has 0 < 2H - sigma(H) <= E                       (divisibility core within the excess)
#   C2: some unitary such H (gcd(H, N/H) = 1) has 0 < 2H - sigma(H) <= E
#   C3: some proper divisor H (no divisibility condition) has 0 < 2H - sigma(H) <= E
#   C1x: best ratio min (2H - sigma(H)) / E over divisibility cores (reported for the failures)
import sys, numpy as np
from math import gcd
from sympy import divisors
LIM = int(sys.argv[1]); EXP_NUM, EXP_DEN = int(sys.argv[2]), int(sys.argv[3])   # only cores H > N^(EXP_NUM/EXP_DEN)
sig = np.zeros(LIM+1, dtype=np.int64)
for k in range(1, LIM+1, 2): sig[k::2*k] += k
prim = []; nab = 0
for N in range(1, LIM+1, 2):
    E = int(sig[N]) - 2*N
    if E <= 0: continue
    nab += 1
    ds0 = divisors(N)[:-1]
    if all(2*h > int(sig[h]) for h in ds0): prim.append((N, E, [h for h in ds0 if h**EXP_DEN > N**EXP_NUM]))
cnt = {'C1': 0, 'C2': 0, 'C3': 0}; fails = {'C1': [], 'C2': [], 'C3': []}
for N, E, ds in prim:
    sN = int(sig[N])
    core = [h for h in ds if sN % int(sig[h]) == 0]
    ok1 = any(0 < 2*h - int(sig[h]) <= E for h in core)
    ok2 = any(0 < 2*h - int(sig[h]) <= E and gcd(h, N//h) == 1 for h in core)
    ok3 = any(0 < 2*h - int(sig[h]) <= E for h in ds)
    for k, ok in (('C1', ok1), ('C2', ok2), ('C3', ok3)):
        if ok: cnt[k] += 1
        else: fails[k].append((N, E, min((2*h - int(sig[h]))/E for h in (core if k != 'C3' else ds) if h > 1) if any(h > 1 for h in (core if k != 'C3' else ds)) else None))
print('odd abundant N <= %d: %d; primitive: %d; cores restricted to H > N^(%d/%d)' % (LIM, nab, len(prim), EXP_NUM, EXP_DEN))
for k in cnt:
    f = fails[k]
    print('%s holds for %d, fails for %d; first failures: %s' % (k, cnt[k], len(f), f[:8]))
    if f: print('   worst best-ratio among failures: %s' % (max(f, key=lambda t: t[2] or 0),))
