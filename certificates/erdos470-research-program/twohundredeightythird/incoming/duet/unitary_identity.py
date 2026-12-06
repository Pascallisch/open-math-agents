# For sigma(N) = 2N + E and r^a || N, H = N / r^a:  (2H - sigma(H)) * sigma(r^a) = 2H*sigma(r^(a-1)) - E.
# Check on all odd abundant N <= LIM, and record for primitive N the least unitary-core deficiency relative to E.
import sys, numpy as np
from sympy import factorint, divisors
LIM = int(sys.argv[1])
sig = np.zeros(LIM+1, dtype=np.int64)
for k in range(1, LIM+1, 2): sig[k::2*k] += k
S = lambda r, a: (r**(a+1) - 1)//(r - 1)
checks = viol = 0; ratios = []
for N in range(1, LIM+1, 2):
    E = int(sig[N]) - 2*N
    if E <= 0: continue
    best = None
    for r, a in factorint(N).items():
        H = N // r**a; dH = 2*H - int(sig[H]); checks += 1
        if dH*S(r, a) != 2*H*S(r, a-1) - E: viol += 1
        if dH > 0: best = dH if best is None else min(best, dH)
    if all(2*h > int(sig[h]) for h in divisors(N)[:-1]): ratios.append((best/E, N, E))
ratios.sort()
print('odd abundant N <= %d: unitary deletions checked %d, identity violations %d' % (LIM, checks, viol))
print('primitive N: %d; least unitary-core deficiency / E: min %.4f, median %.4f, max %.4f' % (len(ratios), ratios[0][0], ratios[len(ratios)//2][0], ratios[-1][0]))
print('largest ratios (ratio, N, E):', [(round(t[0], 4), t[1], t[2]) for t in ratios[-6:]])
