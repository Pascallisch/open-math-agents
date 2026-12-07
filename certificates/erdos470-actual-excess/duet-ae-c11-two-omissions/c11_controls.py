# AE-C11 controls: odd strictly primitive abundant N <= X (abundant, every N/p deficient), nonsquare.
# A block p^b passes the E = 2 test iff p^b | E - 2 (since p^b | sigma(N/p^b) + (p-1)E always and p does not divide p - 1).
# Report every N with E != 2 whose failing blocks number exactly 2 (all-but-two pass), with R = N/(PQ), j = (E-2)/(2R).
import sys, numpy as np
from math import gcd, isqrt
from sympy import factorint
X = int(sys.argv[1])
sig = np.ones(X + 1, dtype=np.int64)
for d in range(2, X + 1): sig[d::d] += d
S = lambda n: int(sig[n])
from collections import Counter
nf = Counter(); tot = 0
for N in range(3, X + 1, 2):
    s = S(N)
    if s <= 2 * N or isqrt(N)**2 == N: continue
    f = factorint(N)
    if any(S(N // p) >= 2 * (N // p) for p in f): continue
    tot += 1; E = s - 2 * N
    fail = [p for p, b in f.items() if (E - 2) % p**b]
    nf[len(fail)] += 1
    if len(fail) == 2:
        p, q = fail; P, Q = p**f[p], q**f[q]; R = N // (P * Q)
        print(N, dict(f), "E=%d" % E, "omitted", (P, Q), "R=%d" % R, "j=%d" % ((E - 2) // (2 * R)))
print("X", X, "nonsquare primitive odd", tot, "by number of failing blocks", dict(sorted(nf.items())))
