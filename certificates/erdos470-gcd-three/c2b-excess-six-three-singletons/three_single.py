# Excess E, three odd-exponent primes all of height one: N = p q r m^2, p < q < r odd primes not dividing the odd m.
# s = sigma(m^2), d = 2m^2 - s.  At E = 6, d > 0 is forced with no least-witness assumption:
#   d <= 0  =>  sigma(N) - 2N >= 2m^2((p+1)(q+1)(r+1) - pqr) > 6.
# Put A = s(p+1), c = dp - s.  Then  sigma(N) = 2N + E  <=>  c q r - A q - A r - A + E = 0
#                                   <=>  (c q - A)(c r - A) = T_p := A^2 + c (A - E).
# Endpoint (E > 0):
#   (i)  smallest base: (1+1/q)(1+1/r) < (1+1/p)^2 and sigma(N)/N = 2 + E/N > 2 give  s (p+1)^3 > (s+d) p^3;
#   (ii) c > 0 unless A(2p+7) <= E (then q, r <= E/A; handled by the linear solve below; impossible at E = 6);
#   (iii) for c > 0: both factors negative needs q < r < A/c; opposite signs needs q < A/c; both positive and q < r needs
#         (cq - A)^2 < T_p.  So every q lies in (p, (A + sqrt(max(T_p,0)))/c], and r is determined by q.
# Each q in that window is tested exactly (prime table), or T_p is factored when the window exceeds the table.
import sys, time, bisect
import numpy as np
from math import isqrt
from sympy import isprime, divisors
MMAX = int(sys.argv[1]); ELIST = [int(v) for v in sys.argv[2].split(',')]
PT = int(sys.argv[3]) if len(sys.argv) > 3 else 2*10**7
MMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 1
t0 = time.time()
spf = np.zeros(MMAX+1, dtype=np.int64)
for i in range(2, isqrt(MMAX)+1):
    if spf[i] == 0:
        blk = spf[i*i::i]; blk[blk == 0] = i; spf[i*i::i] = blk
sv = np.ones(PT+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PT)+1):
    if sv[i]: sv[i*i::i] = False
primes = np.nonzero(sv)[0][1:].tolist()

sols = set(); nm = 0; np_tests = 0; nq_tests = 0; fact = []; zeroT = []; cls = {}
def add(N, p, q, r, m, E):
    sols.add((N, p, q, r, m, E))
for m in range(MMIN | 1, MMAX+1, 2):
    s = 1; x = m
    while x > 1:
        f = int(spf[x]) or x; e = 0
        while x % f == 0: x //= f; e += 1
        s *= (f**(2*e+1) - 1)//(f - 1)
    M2 = m*m; d = 2*M2 - s
    Emax = max(ELIST)
    if d <= 0 and 2*M2 == 0: continue
    if d <= 0 and Emax <= 6: continue          # forced at E = 6 (header)
    nm += 1
    i = 0
    while True:
        if i >= len(primes): fact.append(('p-table', m)); break
        p = primes[i]; i += 1
        if s*(p+1)**3 <= (s+d)*p**3: break     # (i)
        if m % p == 0: continue
        np_tests += 1
        A = s*(p+1); c = d*p - s
        if d <= 0 and A*(2*p+7) > Emax: break   # d <= 0: only the linear lane, which needs A(2p+7) <= E
        for E in ELIST:
            if c <= 0:                          # (ii) linear in r: (cq - A) r = A q + A - E
                if A*(2*p+7) > E: continue
                for q in primes[i:]:
                    if A*(q + 1) > E: break
                    den = c*q - A; num = A*q + A - E
                    if den != 0 and num % den == 0:
                        r = num//den
                        if r > q and m % q and m % r and isprime(r): add(p*q*r*M2, p, q, r, m, E)
                continue
            T = A*A + c*(A - E)
            if T == 0:                          # (cq-A)(cr-A) = 0 forces q = A/c (r > q): a family only if A/c is a prime > p
                fam = A % c == 0 and A//c > p and isprime(A//c) and m % (A//c)
                zeroT.append((m, p, E, 'FAMILY q=%d' % (A//c) if fam else 'no prime q')); continue
            qmax = (A + isqrt(max(T, 0)))//c + 1
            if qmax <= PT:
                for q in primes[i:bisect.bisect_right(primes, qmax)]:
                    nq_tests += 1
                    a = c*q - A
                    if a == 0 or T % a: continue
                    b = T//a + A
                    if b % c: continue
                    r = b//c
                    if r > q and m % q and m % r and isprime(r): add(p*q*r*M2, p, q, r, m, E)
            else:
                fact.append(('T', m, p, E))
                for a in divisors(abs(T)):
                    for aa in (a, -a):
                        if (aa + A) % c: continue
                        q = (aa + A)//c
                        b = T//aa + A
                        if b % c: continue
                        r = b//c
                        if p < q < r and m % q and m % r and isprime(q) and isprime(r): add(p*q*r*M2, p, q, r, m, E)
from sympy import divisor_sigma
for (N, p, q, r, m, E) in sols: assert int(divisor_sigma(N)) == 2*N + E
print('odd %d <= m <= %d with m^2 deficient (or all, if E > 6 allowed): %d; smallest-base tests %d; q tests %d; table %d; factored T %d; T=0 %d (%.0fs)'
      % (MMIN, MMAX, nm, np_tests, nq_tests, PT, len(fact), len(zeroT), time.time()-t0))
for f in fact: print('FACTORED', f)
for z in zeroT: print('T=0', z)
for (N, p, q, r, m, E) in sorted(sols, key=lambda t: (t[5], t[0])):
    print('E=%d N=%d = %d*%d*%d*%d^2  N mod 8 = %d' % (E, N, p, q, r, m, N % 8))
print('E6 solutions:', sorted(t for t in sols if t[5] == 6))
