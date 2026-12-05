# Exact check of Lemma 9 on H = 906465 for primes q in the old "genuine jump" range
# (s-183)/2 < q <= s-183, exponent 1: holes of P(Hq) on [0, X] with X = 120 q + sigma(H)
# (beyond that the consecutive-run argument applies, and the top is the mirror).
import numpy as np, sys
from sympy import divisors, primerange
H = 906465; divs = divisors(H); sig = sum(divs); s = sig - H
A = np.zeros(s + 1, dtype=bool); A[0] = True
for d in divs[:-1]:
    A[d:] |= A[:-d].copy()
Sig = np.zeros(sig + 1, dtype=bool); Sig[:s + 1] = A; Sig[H:H + s + 1] |= A
L = [int(x) for x in np.flatnonzero(~A[:100])]
print("s", s, "D", H - s, "low holes", L)
Avals = np.flatnonzero(A[:200])
lo, hi = (s - 183) // 2 + 1, s - 183
step = int(sys.argv[1]) if len(sys.argv) > 1 else 1
off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
ps = list(primerange(lo, hi + 1))[off::step]
bad = 0
for q in ps:
    X = 120 * q + sig
    B = np.zeros(X + 1, dtype=bool)
    for v in Avals:
        st = q * int(v)
        if st > X: break
        e = min(X + 1, st + sig + 1)
        B[st:e] |= Sig[:e - st]
    h = [int(x) for x in np.flatnonzero(~B[:X + 1 - sig])]
    if h != L:
        bad += 1; print("FAIL", q, h[:20])
print("primes tested", len(ps), "of", len(list(primerange(lo, hi + 1))), "failures", bad)
