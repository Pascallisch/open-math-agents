# Exact E=6 mixed terminal: N = H * p * q^2, H odd deficient, p != q odd primes not dividing H (covers both
# orientations: the singleton may be smaller or larger than the square base). With s = sigma(H), d = 2H - s:
#   sigma(N) = 2N + 6  <=>  (p d - s) q^2 - (p+1) s q - ((p+1) s - 6) = 0.
# Needs p d - s >= 1. Exact split: if p < 2s/d + 2, solve the quadratic in q; otherwise q <= 8s/(3d) + 2
# (from p d - s >= p d / 2 and p >= 3), and then p = (s(q^2+q+1) - 6)/(d q^2 - s q - s).
import sys, time, bisect
from math import isqrt
import numpy as np
from sympy import isprime
X = int(sys.argv[1])
t0 = time.time()
sig = np.zeros(X+1, dtype=np.int64)
for dd in range(1, X+1, 2): sig[dd::2*dd] += dd
PMAX = 8*X + 100
sv = np.ones(PMAX+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PMAX)+1):
    if sv[i]: sv[i*i::i] = False
primes = np.nonzero(sv)[0][1:].tolist()   # odd primes
sols = set(); ncores = 0; work = 0
for H in range(1, X+1, 2):
    s = int(sig[H]); d = 2*H - s
    if d <= 0: continue
    ncores += 1
    b1 = 2*s//d + 2
    for p in primes[:bisect.bisect_right(primes, b1)]:
        a = p*d - s
        if a < 1: continue
        work += 1
        B = (p+1)*s; C = (p+1)*s - 6
        D = B*B + 4*a*C; r = isqrt(D)
        if r*r != D or (B + r) % (2*a): continue
        q = (B + r)//(2*a)
        if q >= 3 and q != p and isprime(q) and H % p and H % q:
            sols.add((H*p*q*q, H, p, q))
    b2 = 8*s//(3*d) + 2
    for q in primes[:bisect.bisect_right(primes, b2)]:
        den = d*q*q - s*q - s
        if den <= 0: continue
        work += 1
        num = s*(q*q + q + 1) - 6
        if num % den: continue
        p = num//den
        if p >= 3 and p != q and isprime(p) and H % p and H % q:
            sols.add((H*p*q*q, H, p, q))
for (N, H, p, q) in sols:
    assert int(sig[H])*(p+1)*(q*q+q+1) == 2*N + 6
Ns = sorted({t[0] for t in sols})
print('deficient odd cores H <= %d: %d; candidate tests %d; mixed E=6 solutions (H,p,q): %d; distinct N: %d (%.0fs)'
      % (X, ncores, work, len(sols), len(Ns), time.time()-t0))
for t in sorted(sols): print('N=%d H=%d p=%d q=%d (q squared) 5|N=%s 3|N=%s' % (t[0], t[1], t[2], t[3], t[0] % 5 == 0, t[0] % 3 == 0))
print('weird (5 does not divide N):', [t for t in sorted(sols) if t[0] % 5])
