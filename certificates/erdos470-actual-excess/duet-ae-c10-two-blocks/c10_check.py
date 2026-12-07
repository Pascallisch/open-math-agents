# AE-C10 replay of the two-block identity and the derived inequalities on every pair of blocks
# of every odd primitive abundant N <= X (abundant, every N/p deficient). Exact integer arithmetic;
# only the reported ratios use floats.
#   identity  P Q K = (pP + qQ - 1) s + D E,  K = pq s - 2 D R,  s = sigma(R), D = (p-1)(q-1)
#   C10.1     min(P,Q) < (p+q) s + D E / max(P,Q)            (needs K >= 1)
#   C9 size   B k = sigma(N/B) + (r-1) E with k >= 1          for every block B = r^c
#   C10.3     R >= N/(2DE)  or  4 (p+q) R^2 (sqrt(2N) + (r-1)E) > N,  r the prime of the larger block
import sys, math, numpy as np
from sympy import factorint
X = int(sys.argv[1])
sig = np.ones(X + 1, dtype=np.int64)
for d in range(2, X + 1): sig[d::d] += d
S = lambda n: int(sig[n])
npr = npairs = 0; worst_min = 0.0; worst_R = None
for N in range(3, X + 1, 2):
    s = S(N)
    if s <= 2 * N: continue
    f = factorint(N)
    if any(S(N // p) >= 2 * (N // p) for p in f): continue
    npr += 1; E = s - 2 * N
    for r, c in f.items():
        B = r**c; num = S(N // B) + (r - 1) * E
        assert num % B == 0 and num // B >= 1
    ps = sorted(f)
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            p, q = ps[i], ps[j]; P, Q = p**f[p], q**f[q]; R = N // (P * Q); sR = S(R); D = (p - 1) * (q - 1)
            K = p * q * sR - 2 * D * R
            assert P * Q * K == (p * P + q * Q - 1) * sR + D * E and K >= 1
            m, Mx = min(P, Q), max(P, Q); rr = p if P == Mx else q
            assert m * Mx < (p + q) * Mx * sR + D * E          # C10.1 times max
            assert 2 * D * E * R >= N or 4 * (p + q) * R * R * (math.isqrt(2 * N) + 1 + (rr - 1) * E) > N
            npairs += 1
            worst_min = max(worst_min, m / ((p + q) * sR))
            if N >= 10**5:
                t = R * math.sqrt(p + q) / N**0.25
                if worst_R is None or t < worst_R[0]: worst_R = (t, N, dict(f), p, q, E)
print("X", X, "primitive odd", npr, "pairs", npairs)
print("max over pairs of min(P,Q)/((p+q) sigma(R)):", round(worst_min, 6))
print("min over N>=1e5 of R sqrt(p+q)/N^(1/4):", worst_R)
