# Deletion identity at arbitrary rank. H odd with sigma(H) = 2H - delta, delta > 0; r^a || H; M = H / r^a,
# d = 2M - sigma(M). Claim:  d * sigma(r^a) = delta + 2 M sigma(r^(a-1)).
# Consequences checked: d > 2M/(r+1) (so d <= D forces M < D(r+1)/2), and d - delta has the sign of 2M - delta*r.
import sys, numpy as np
from sympy import factorint
X = int(sys.argv[1]); DMAX = int(sys.argv[2])
sig = np.zeros(X+1, dtype=np.int64)
for k in range(1, X+1, 2): sig[k::2*k] += k
S = lambda r, a: (r**(a+1) - 1)//(r - 1)
cores = [H for H in range(3, X+1, 2) if 0 < 2*H - sig[H] <= DMAX]
viol = 0; dels = 0; small = []
for H in cores:
    delta = 2*H - int(sig[H])
    for r, a in factorint(H).items():
        M = H // r**a; d = 2*M - int(sig[M]); dels += 1
        ok = d*S(r, a) == delta + 2*M*S(r, a-1)
        ok &= d*(r+1) > 2*M
        ok &= (d > delta) == (2*M > delta*r)
        if not ok: viol += 1; print('VIOLATION', H, r, a)
        if d <= DMAX: small.append((H, delta, r, a, M, d))
print('odd H <= %d with 0 < deficiency <= %d: %d; deletions %d; violations %d' % (X, DMAX, len(cores), dels, viol))
print('deletions leaving deficiency <= %d: %d' % (DMAX, len(small)))
for t in small: print('H=%d delta=%d delete %d^%d -> M=%d d=%d  (M < D(r+1)/2: %s)' % (t + (t[4] < DMAX*(t[2]+1)/2,)))
