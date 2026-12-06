# Independent enumeration: all N = p q r m^2 <= LIM (p<q<r odd primes, m odd, coprime) with 0 < sigma(N) - 2N <= EMAX.
# For fixed (m, p, q), E(r) = r*(s(p+1)(q+1) - 2m^2 pq) + s(p+1)(q+1) is linear in r; every prime r > q in the
# window 0 < E(r) <= EMAX with N <= LIM is listed; sigma(N) is then recomputed from scratch by sympy.
import sys
import numpy as np
from math import isqrt
from sympy import divisor_sigma, isprime, factorint
LIM = int(sys.argv[1]); EMAX = int(sys.argv[2])
PL = LIM//15 + 2
sv = np.ones(PL+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PL)+1):
    if sv[i]: sv[i*i::i] = False
pr = np.nonzero(sv)[0][1:].tolist()
import bisect
out = set(); m = 1
while 105*m*m <= LIM:
    M2 = m*m; s = int(divisor_sigma(M2))
    for i, p in enumerate(pr):
        if p*(p+2)*(p+4)*M2 > LIM: break
        if m % p == 0: continue
        for j in range(i+1, len(pr)):
            q = pr[j]
            if p*q*(q+2)*M2 > LIM: break
            if m % q == 0: continue
            beta = s*(p+1)*(q+1); alpha = beta - 2*M2*p*q
            rhi = LIM//(p*q*M2)
            if alpha >= 0:
                cand = range(q+1, rhi+1) if beta + alpha*(q+1) <= EMAX else []
                cand = [r for r in cand if alpha*r + beta <= EMAX]
            else:
                lo = max(q+1, -(-(beta - EMAX)//(-alpha))); hi = min(rhi, (beta - 1)//(-alpha))
                cand = pr[bisect.bisect_left(pr, lo):bisect.bisect_right(pr, hi)] if lo <= hi else []
            for r in cand:
                if r > q and r % 2 and m % r and isprime(r):
                    N = p*q*r*M2; E = int(divisor_sigma(N)) - 2*N
                    if 0 < E <= EMAX: out.add((E, N, p, q, r, m))
    m += 2
for t in sorted(out): print('E=%d N=%d = %d*%d*%d*%d^2' % t)
