# AE-C8: perfect powers among F_x(p) = Phi_p(x)/p^eps (eps = 1 iff p | x - 1), x odd prime < XMAX, p odd prime <= PMAX.
# A pair of bases with unequal powers of L needs one of its two values to be such a perfect power (exponent >= 2).
import sys, gmpy2
from gmpy2 import mpz
from sympy import primerange, perfect_power
XMAX, PMAX = int(sys.argv[1]), int(sys.argv[2])
hits = []; n = 0
XMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 3
for x in primerange(XMIN, XMAX):
    for p in primerange(3, PMAX + 1):
        V = (mpz(x)**p - 1) // (x - 1)
        if (x - 1) % p == 0: V //= p
        n += 1
        if gmpy2.is_power(V):
            pp = perfect_power(int(V)) if V < mpz(10)**60 else 'big'
            hits.append((x, p, int(V) if V < mpz(10)**60 else 'big', pp))
print('values tested %d (%d <= x < %d, p <= %d); perfect powers: %s' % (n, XMIN, XMAX, PMAX, hits))
