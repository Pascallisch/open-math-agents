# AE-C7 (Claude Duet): is Phi_p(r) / p^eps a perfect power (exponent >= 2) for r in {3, 5, 7} and odd primes p <= PMAX?
# (eps = 1 iff r = 1 mod p.)  This is the only way the two-base sets {3, 5} and {3, 7} survive with unequal powers.
import sys, gmpy2
from gmpy2 import mpz
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
for r in (3, 5, 7):
    hits = []; n = 0; p = 3
    while p <= PMAX:
        V = (mpz(r)**p - 1) // (r - 1)
        if V % p == 0: V //= p
        n += 1
        if gmpy2.is_power(V): hits.append((p, int(V) if V < 10**30 else 'big'))
        p = int(gmpy2.next_prime(p))
    print('r = %d: odd primes p <= %d tested: %d; perfect powers: %s' % (r, PMAX, n, hits))
