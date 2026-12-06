# Independent enumeration: all N = p * q^3 * m^2 <= LIM (p != q odd primes, m odd, gcd(pq, m) = 1, m^2 deficient),
# sigma computed from the factorization directly; prints every N with 0 < sigma(N) - 2N <= EMAX.
import sys
from sympy import factorint
import numpy as np
from math import isqrt
LIM = int(sys.argv[1])
PL = LIM//27 + 2
sv = np.ones(PL+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PL)+1):
    if sv[i]: sv[i*i::i] = False
pr = np.nonzero(sv)[0][1:].tolist()
EMAX = int(sys.argv[2])
def sig2(m):
    r = 1
    for p, e in factorint(m).items(): r *= (p**(2*e+1)-1)//(p-1)
    return r
out = []
for q in pr:
    Q = q**3
    if 3*Q > LIM: break
    m = 1
    while 3*Q*m*m <= LIM:
        if m % q:
            s = sig2(m); M2 = m*m
            if 2*M2 - s > 0:
                for p in pr:
                    N = p*Q*M2
                    if N > LIM: break
                    if p == q or m % p == 0: continue
                    E = s*(p+1)*(q+1)*(q*q+1) - 2*N
                    if 0 < E <= EMAX: out.append((E, N, p, q, m))
        m += 2
for E, N, p, q, m in sorted(out): print('E=%d N=%d = %d*%d^3*%d^2' % (E, N, p, q, m))
