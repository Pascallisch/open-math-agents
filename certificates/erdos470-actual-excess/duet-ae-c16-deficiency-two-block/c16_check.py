# AE-C16 replay: deficiency-aware form of C12 on every pair of blocks of every odd strictly primitive abundant N <= X.
# d = 2R - sigma(R) >= 1 (R deficient), k = |kappa_p| for the smaller prime p.
# Checks:  L1'  min(p,q) < 4R/d ;  kappa_p > 0 => p < 2R/d ;  kappa_p < 0 => p > 2R/d and q - 1 < p sigma(R)/k ;
#          T'   N d^3 < 2^16 R^10 when kappa_p < 0, N < 32 R^6 when kappa_p > 0 ;
#          T''  bottleneck combination (P < 4qR, Q free) : N (d k)^3 < 2^16 R^10.
import sys, math, numpy as np
from sympy import factorint
X = int(sys.argv[1])
sig = np.ones(X + 1, dtype=np.int64)
for t in range(2, X + 1): sig[t::t] += t
S = lambda n: int(sig[n])
npr = npairs = nneg = nbot = 0; best = None; dstat = {}
for N in range(3, X + 1, 2):
    s = S(N)
    if s <= 2 * N: continue
    f = factorint(N)
    if any(S(N // p) >= 2 * (N // p) for p in f): continue
    npr += 1; ps = sorted(f)
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            p, q = ps[i], ps[j]; P, Q = p**f[p], q**f[q]; R = N // (P * Q); sR = S(R); d = 2 * R - sR
            assert d >= 1 and p * d < 4 * R
            kap = p * sR - 2 * (p - 1) * R; assert kap == 2 * R - p * d and kap != 0
            if kap > 0:
                assert p * d < 2 * R and N < 32 * R**6
            else:
                nneg += 1; k = -kap
                assert p * d > 2 * R and (q - 1) * k < p * sR and N * d**3 < 2**16 * R**10
                if P < 4 * q * R and not (Q < 4 * p * R):
                    nbot += 1; assert N * (d * k)**3 < 2**16 * R**10
                    t = math.log(R) / math.log(N)
                    if best is None or t < best[0]: best = (round(t, 4), N, dict(f), (P, Q), 'd', d, 'k', k)
            dstat[min(d, 9)] = dstat.get(min(d, 9), 0) + 1
            npairs += 1
print('X', X, 'primitive odd', npr, 'pairs', npairs, 'kappa_p<0 pairs', nneg, 'bottleneck pairs', nbot, 'all assertions passed')
print('smallest log R/log N in the bottleneck combination:', best)
print('pairs by deficiency d of R (9 = 9 or more):', dict(sorted(dstat.items())))
