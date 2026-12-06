# Exact cube/square terminal at small excess: N = A p^3 q^2, A odd deficient, p != q odd primes not dividing A,
# sigma(N) = 2N + E for E in ELIST. Both orientations (p<q and p>q). s = sigma(A), d = 2A - s > 0.
# Branch 1 (p < 2s/d + 2): W = s*sigma(p^3), L = 2A p^3 - W must be > 0; L q^2 - W q - (W - E) = 0 (square disc).
# Branch 2 (p >= 2s/d + 2): then L >= (5/18) d p^3 and W <= (40/27) s p^3 give q < 16 s/(3 d) + 1; for each such q,
#   c = s(q^2+q+1), e = d q^2 - s(q+1) > 0 and e p^3 - c p^2 - c p - (c - E) = 0; integer root located near the real root.
import sys, time, bisect
from math import isqrt
import numpy as np
from sympy import isprime
X = int(sys.argv[1]); ELIST = [int(v) for v in sys.argv[2].split(",")]
t0 = time.time()
sig = np.zeros(X+1, dtype=np.int64)
for k in range(1, X+1, 2): sig[k::2*k] += k
PMAX = 12*X + 100
sv = np.ones(PMAX+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PMAX)+1):
    if sv[i]: sv[i*i::i] = False
primes = np.nonzero(sv)[0][1:].tolist()
sols = set(); ncores = 0; work = 0
def rec(A, p, q, E):
    if p != q and A % p and A % q and isprime(p) and isprime(q):
        N = A*p**3*q*q
        assert int(sig[A])*(p**4-1)//(p-1)*(q*q+q+1) == 2*N + E
        sols.add((E, N, A, p, q))
for A in range(1, X+1, 2):
    s = int(sig[A]); d = 2*A - s
    if d <= 0: continue
    ncores += 1
    for p in primes[:bisect.bisect_right(primes, 2*s//d + 2)]:
        W = s*(p**4 - 1)//(p - 1); L = 2*A*p**3 - W
        if L <= 0: continue
        work += 1
        for E in ELIST:
            Dd = W*W + 4*L*(W - E)
            if Dd < 0: continue
            r = isqrt(Dd)
            if r*r == Dd and (W + r) % (2*L) == 0:
                q = (W + r)//(2*L)
                if q >= 3: rec(A, p, q, E)
    pb = 2*s//d + 2
    for q in primes[:bisect.bisect_right(primes, 16*s//(3*d) + 2)]:
        c = s*(q*q + q + 1); e = d*q*q - s*(q + 1)
        if e <= 0: continue
        work += 1
        # exact integer root: every root exceeds c/e, and f is increasing on [c/e, inf)
        lo = c//e
        f = lambda p: e*p**3 - c*p*p - c*p - c
        hi = lo + 1
        while f(hi) < 0: hi = 2*hi
        while lo < hi:
            mid = (lo + hi)//2
            if f(mid) < 0: lo = mid + 1
            else: hi = mid
        for p in (lo - 1, lo):
            if p < pb or p < 3: continue
            for E in ELIST:
                if e*p**3 - c*p*p - c*p - (c - E) == 0: rec(A, p, q, E)
print('deficient odd cores A <= %d: %d; candidate tests %d; solutions %d (%.0fs)' % (X, ncores, work, len(sols), time.time()-t0))
for t in sorted(sols): print('E=%d N=%d A=%d p=%d (cubed) q=%d (squared)' % t)
