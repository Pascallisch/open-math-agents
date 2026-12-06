# E in {4, 8}: sigma(N) = 2(N + E/2) with E/2 even... (N + 2, N + 4 odd) => v2(sigma(N)) = 1 => exactly one prime p has odd
# exponent a, with sigma(p^a) = 2 mod 4, i.e. p = 1 mod 4 and a = 1 mod 4. So N = p^a m^2, p prime, p not dividing m, m odd.
# Exact traversal over odd m <= MMAX, a in {1, 5, 9, 13, 17}: with s = sigma(m^2), d = 2m^2 - s,
#   a = 1:  p = (s - E)/d exactly (needs d > 0);
#   a >= 5: d p^(a+1) = 2 m^2 p^a - E p + E - s, so 0 < 2m^2/d - p = (E p - E + s)/(d p^a); every candidate is tested exactly
#           among p in [P - 3, P] with P = floor(2m^2/d), and all p <= 101 (small p where the correction may exceed 3).
# Weirdness (checkpoint 36): E = 4 weird iff 3 does not divide N; E = 8 weird iff neither 7 nor 15 divides N.
# Abundant m^2 (d <= 0) are skipped: N would have the abundant proper divisor m^2 (a least witness has none).
import sys, time
import numpy as np
from sympy import isprime, primerange
MMAX = int(sys.argv[1]); ELIST = [int(v) for v in sys.argv[2].split(",")]
t0 = time.time()
spf = np.zeros(MMAX+1, dtype=np.int64)
for i in range(2, int(MMAX**0.5)+1):
    if spf[i] == 0:
        blk = spf[i*i::i]; blk[blk == 0] = i; spf[i*i::i] = blk
small = list(primerange(3, 102))
sols = []; nm = 0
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
        if (s - E) > 0 and (s - E) % d == 0:
            p = (s - E)//d
            if p > 2 and m % p and isprime(p): sols.append((E, p, 1, m))
        P = 2*M2//d
        for p in set(list(range(max(3, P-3), P+1)) + small):
            if m % p == 0 or p % 4 != 1: continue
            for a in (5, 9, 13, 17):
                if s*(p**(a+1) - 1)//(p - 1) == 2*M2*p**a + E and isprime(p): sols.append((E, p, a, m))
print('odd m <= %d with m^2 deficient: %d (%.0fs)' % (MMAX, nm, time.time() - t0))
for E, p, a, m in sorted(sols):
    N = p**a*m*m
    weird = {4: N % 3 != 0, 8: N % 7 != 0 and N % 15 != 0}.get(E, 'n/a')
    print('E=%d N=%d = %d^%d * %d^2  weird=%s' % (E, N, p, a, m, weird))
print('solutions:', len(sols))
