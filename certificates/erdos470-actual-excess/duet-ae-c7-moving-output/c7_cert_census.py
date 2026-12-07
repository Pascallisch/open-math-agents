# AE-C7: per-L certificates (c7_cert.cert) for every prime L < 10^LDIG that is a prime-power value Phi_d(r)/d^eps of some
# odd prime base r < RMAX (any configuration has such an L: take its smallest base).  Reports excluded / skipped
# (an odd d | L - 1 above DMAX) / not excluded.
import sys, math, gmpy2
from gmpy2 import mpz, iroot, is_prime
from c7_cert import cert
RMAX = int(sys.argv[1]); LDIG = int(sys.argv[2]); DMAX = int(sys.argv[3])
Ls = {}
r = 3
while r < RMAX:
    d = 3
    while (d - 1) * math.log10(r) < LDIG + 6:
        V = (mpz(r)**d - 1) // (r - 1)
        if V % d == 0: V //= d
        for j in range(1, 80):
            if mpz(2)**j > V: break
            L, ex = iroot(V, j)
            if ex and is_prime(L):
                if L < mpz(10)**LDIG: Ls.setdefault(int(L), []).append((r, d))
                break
        d = int(gmpy2.next_prime(d))
    r = int(gmpy2.next_prime(r))
exc = 0; skip = []; bad = []; Umax = 0
for L in sorted(Ls):
    U, ds, bases, tail = cert(L, DMAX=DMAX)
    if U is None: skip.append(L); continue
    Umax = max(Umax, U)
    if U < 2: exc += 1
    else: bad.append((L, U, bases))
print('L values (prime, < 10^%d, from a base r < %d): %d' % (LDIG, RMAX, len(Ls)))
print('excluded (U(L) < 2): %d; largest U among them %.6f' % (exc, Umax))
print('skipped (an odd d | L-1 above %d): %d; smallest skipped %s' % (DMAX, len(skip), skip[:5]))
print('not excluded: %s' % bad)
