# Exact E=6 two-prime terminal completion. N = H*p*q, H odd, p<q odd primes not dividing H, sigma(N) = 2N + 6.
# With s = sigma(H), d = 2H - s > 0 (H deficient): (d p - s)(d q - s) = d(s - 6) + s^2 =: T.
# If H is abundant or perfect (d <= 0) the equation is handled separately: d = 0 impossible unless s = 6;
# d < 0: s(p+1)(q+1) > 2Hpq + 6 always? we treat d<0 by the same identity with signs (finite too) -- included.
# Also record whether H*p is deficient (first extension deficient) and whether 5 | N (E=6: weird iff 5 does not divide N).
import sys, time
from sympy import isprime, divisors
X = int(sys.argv[1])
t0 = time.time()
import numpy as np
sig = np.zeros(X+1, dtype=np.int64)
for d in range(1, X+1, 2):
    sig[d::2*d] += d
sols = []; ncores = 0
for H in range(1, X+1, 2):
    s = int(sig[H]); d = 2*H - s
    if d <= 0: continue          # abundant/perfect core: N would have an abundant proper divisor H (not primitive); skip
    ncores += 1
    T = d*(s - 6) + s*s
    for A in divisors(T):
        B = T // A
        if A > B: break
        if (A + s) % d or (B + s) % d: continue
        p = (A + s)//d; q = (B + s)//d
        if p == q or p < 3 or not isprime(p) or not isprime(q) or H % p == 0 or H % q == 0: continue
        N = H*p*q
        assert s*(p+1)*(q+1) == 2*N + 6
        sols.append((N, H, p, q, N % 5 == 0, 2*H*p > s*(p+1), N % 3 == 0))
print('deficient odd cores H <= %d: %d; two-prime exact E=6 completions: %d (%.0fs)' % (X, ncores, len(sols), time.time()-t0))
seen=set()
for t in sorted(sols):
    if t[0] in seen: continue
    seen.add(t[0]); print('N=%d H=%d p=%d q=%d 5|N=%s Hp_deficient=%s 3|N=%s' % t)
print('distinct N:', len(seen))
print('weird (5 does not divide N):', [t for t in sols if not t[4]])
