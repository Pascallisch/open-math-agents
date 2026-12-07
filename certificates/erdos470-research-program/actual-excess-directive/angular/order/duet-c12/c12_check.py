# AE-C12 replay: every pair of blocks P = p^a, Q = q^b of every odd strictly primitive abundant N <= X.
# Checks, with exact integers:
#   L1  min(p, q) < 4R
#   L2  q < 2RP and p < 2RQ
#   L3  kappa_p = p sigma(R) - 2(p-1)R is nonzero; kappa_p > 0 => P < sigma(R); kappa_p < 0 => q - 1 < p sigma(R)
#   L4  (Q < 4pR or P < 8pqR) and (P < 4qR or Q < 8pqR)
#   C9  Q^2 < 2qN and P^2 < 2pN
#   T   N < 2^16 R^10
# and reports the smallest log R / log N, overall and by exponent pair type.
import sys, math, numpy as np
from sympy import factorint
X = int(sys.argv[1])
sig = np.ones(X + 1, dtype=np.int64)
for d in range(2, X + 1): sig[d::d] += d
S = lambda n: int(sig[n])
npr = npairs = 0; worst = {}
for N in range(3, X + 1, 2):
    s = S(N)
    if s <= 2 * N: continue
    f = factorint(N)
    if any(S(N // p) >= 2 * (N // p) for p in f): continue
    npr += 1
    ps = sorted(f)
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            p, q = ps[i], ps[j]; a, b = f[p], f[q]; P, Q = p**a, q**b; R = N // (P * Q); sR = S(R)
            assert min(p, q) < 4 * R
            assert q < 2 * R * P and p < 2 * R * Q
            for (u, U, v, V) in ((p, P, q, Q), (q, Q, p, P)):
                k = u * sR - 2 * (u - 1) * R
                assert k != 0
                if k > 0: assert U < sR
                else: assert v - 1 < u * sR
            assert (Q < 4 * p * R or P < 8 * p * q * R) and (P < 4 * q * R or Q < 8 * p * q * R)
            assert Q * Q < 2 * q * N and P * P < 2 * p * N
            assert N < 2**16 * R**10
            npairs += 1
            t = math.log(R) / math.log(N) if R > 1 else 0.0
            key = (min(a, b, 3), max(a, b) if max(a, b) < 3 else 3)
            if key not in worst or t < worst[key][0]: worst[key] = (round(t, 4), N, dict(f), (P, Q))
print("X", X, "primitive odd", npr, "pairs", npairs, "all assertions passed")
for k in sorted(worst): print("exponent type (min,max capped at 3)", k, "smallest log R/log N:", worst[k])
