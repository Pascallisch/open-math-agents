# E = 6, exactly two odd-exponent primes, both of exponent one: N = p q m^2 (p < q primes not dividing m, m odd).
# s = sigma(m^2), d = 2m^2 - s > 0 (m^2 deficient; an abundant m^2 would be an abundant proper divisor).
# sigma(N) = 2N + 6  <=>  (d p - s)(d q - s) = T := d(s - 6) + s^2.
# Bound on the terminal bases: p < q gives (dp - s)^2 < T <= (s + d/2)^2, so p <= 2s/d (the smaller base is bounded by the core
# index alone) and q = (T/(dp - s) + s)/d <= (T + s)/d. Every p up to 2s/d is tested exactly (prime table, or factoring T when
# 2s/d exceeds the table). Weird iff 5 does not divide N (checkpoint 36).
import sys, time
import numpy as np
from math import isqrt
from sympy import isprime, divisors
MMAX = int(sys.argv[1]); PT = 2*10**7; ELIST = [int(v) for v in sys.argv[2].split(',')]
t0 = time.time()
spf = np.zeros(MMAX+1, dtype=np.int64)
for i in range(2, isqrt(MMAX)+1):
    if spf[i] == 0:
        blk = spf[i*i::i]; blk[blk == 0] = i; spf[i*i::i] = blk
sv = np.ones(PT+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PT)+1):
    if sv[i]: sv[i*i::i] = False
primes = np.nonzero(sv)[0][1:].tolist()
import bisect
sols = set(); nm = 0; fact_fallback = 0; work = 0
for m in range(1, MMAX+1, 2):
    s = 1; x = m
    while x > 1:
        p = int(spf[x]) or x; e = 0
        while x % p == 0: x //= p; e += 1
        s *= (p**(2*e+1) - 1)//(p - 1)
    M2 = m*m; d = 2*M2 - s
    if d <= 0: continue
    nm += 1
    for E in ELIST:
      T = d*(s - E) + s*s
      pmax = 2*s//d + 1
      if pmax <= PT:
          lo = s//d + 1
          cand = primes[bisect.bisect_left(primes, lo):bisect.bisect_right(primes, pmax)]
          work += len(cand)
          for p in cand:
              a = d*p - s
              if a > 0 and T % a == 0:
                  B = T//a
                  if (B + s) % d == 0:
                      q = (B + s)//d
                      if q > p and m % p and m % q and isprime(q): sols.add((p*q*M2, p, q, m, E))
      else:
          fact_fallback += 1
          for a in divisors(T):
              if a*a >= T: break
              if (a + s) % d: continue
              p = (a + s)//d; B = T//a
              if (B + s) % d: continue
              q = (B + s)//d
              if q > p >= 3 and isprime(p) and isprime(q) and m % p and m % q: sols.add((p*q*M2, p, q, m, E))
from sympy import divisor_sigma
for (N, p, q, m, E) in sols:
    assert int(divisor_sigma(m*m))*(p+1)*(q+1) == 2*N + E
print('odd m <= %d with m^2 deficient: %d; prime candidates %d; factoring fallbacks %d (%.0fs)' % (MMAX, nm, work, fact_fallback, time.time()-t0))
for (N, p, q, m, E) in sorted(sols, key=lambda t: (t[4], t[0])): print('E=%d N=%d = %d*%d*%d^2  5|N=%s 3|N=%s' % (E, N, p, q, m, N % 5 == 0, N % 3 == 0))
print('E=6 weird (5 does not divide N):', [t for t in sorted(sols) if t[4] == 6 and t[0] % 5])
