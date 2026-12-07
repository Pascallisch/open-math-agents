# AE-C2, fast sieve-mode version of n1_div_search.py: same necessary test G | N1 x y - K2 with the exact balance
# window, but f is enumerated only in the classes mod 420 allowed by (A),(B) (n1_fixed_sieve.py), and the window
# (v2: prints a PROGRESS line every 100 admissible e, so an interrupted shard can resume)
# is located with float logs widened by 3 on each side, then checked exactly.  Usage: N1 EMIN EMAX
import sys, math
from math import gcd
import gmpy2
from gmpy2 import mpz
N1 = int(sys.argv[1]); EMIN = int(sys.argv[2]); EMAX = int(sys.argv[3])
K2 = mpz(200027 * 3906945)
from n1_fixed_sieve import classes
cls = {}
for e0, f0 in classes(N1): cls.setdefault(e0, set()).add(f0)
def adm_f(f): return gcd(f + 1, 105) == 1 and f % 316 != 315
l317, l631 = math.log(317), math.log(631)
tests = 0; hits = 0; e_done = 0
for e in range(EMIN, EMAX + 1):
    if e % 2 or e % 3 == 2 or e < 4: continue
    e_done += 1
    if e_done % 100 == 0: print('PROGRESS through e=%d admissible_e=%d tests=%d divisible_pairs=%d' % (e, e_done, tests, hits), flush=True)
    allowed = cls.get(e % 1260, set())
    if not allowed: continue
    lx = (e + 1) * l317
    fhi = int((2 * lx + math.log(N1) + 1) / l631) + 3          # y <= N1 x^2 + K2 (K2 < x^2 here)
    flo = max(1, int(((lx - math.log(N1) - 1) / 2) / l631) - 4)  # x <= N1 y^2 + K2
    x = None
    for r in allowed:
        f = flo + ((r - flo) % 420)
        while f <= fhi:
            if adm_f(f):
                if x is None: x = mpz(317)**(e + 1)
                y = mpz(631)**(f + 1)
                if y <= N1 * x * (x - 1) + K2 - x + 1 and x <= N1 * y * (y - 1) + K2 - y + 1:
                    tests += 1
                    if (N1 * x * y - K2) % (x + y - 1) == 0:
                        hits += 1; print('DIVISIBLE e=%d f=%d' % (e, f), flush=True)
            f += 420
print('N1=%d e in [%d,%d] admissible_e=%d tests=%d divisible_pairs=%d' % (N1, EMIN, EMAX, e_done, tests, hits))
