# AE-C7 census (Claude Duet): bases r (odd primes) and odd prime heights-plus-one d with Phi_d(r) = d^eps L^j, L prime,
# eps = 1 exactly when d | Phi_d(r) (that is, r = 1 mod d).  These are the only repeated blocks r^(d-1) allowed when L is
# the unique non-Fermat output prime.  Grouped by L: an L with two or more bases is a coincidence that the abundance
# question needs; one base alone gives index < r/(r-1) * 6/5 * (other bases of the same L) and cannot reach 2.
# Range: odd primes r < RMAX, odd primes d with Phi_d(r) below 10^DIG.
import sys
from math import log10
import gmpy2
from gmpy2 import mpz, is_prime, iroot
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
DIG = int(sys.argv[2]) if len(sys.argv) > 2 else 200
def phi(d, r): return (mpz(r)**d - 1) // (r - 1)
found = {}; tests = 0
r = 3
while r < RMAX:
    d = 3
    while (d - 1) * log10(r) < DIG:
        V = phi(d, r); eps = 0
        if V % d == 0: V //= d; eps = 1
        assert V % d != 0
        tests += 1
        for j in range(1, 64):
            if mpz(2)**j > V: break
            L, exact = iroot(V, j)
            if exact and is_prime(L):
                found.setdefault(int(L), []).append((r, d, eps, j)); break
        d = int(gmpy2.next_prime(d))
    r = int(gmpy2.next_prime(r))
multi = {L: v for L, v in found.items() if len(v) > 1}
print('tests %d, distinct L %d, L with two or more bases %d' % (tests, len(found), len(multi)))
for L in sorted(multi): print('L', L, multi[L])
small = sorted(found)[:25]
print('smallest L found:', [(L, found[L]) for L in small])
print('j >= 2 cases:', [(L, v) for L, v in found.items() if any(x[3] >= 2 for x in v)][:20])
