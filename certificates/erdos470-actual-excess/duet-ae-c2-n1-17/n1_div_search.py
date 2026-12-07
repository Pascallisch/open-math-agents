# AE-C2: N1 fixed (default 17).  On the optional-631 branch, Lemma S gives c G = N1 x y - K2 with
# x = 317^(e+1), y = 631^(f+1), G = x + y - 1, c = 2600351 sigma(T); so G | N1 x y - K2 is NECESSARY.
# Balance (exact): G divides N1 x(x-1) + K2 > 0 and N1 y(y-1) + K2 > 0, so y <= N1 x(x-1) + K2 - x + 1 and
# x <= N1 y(y-1) + K2 - y + 1.  For every admissible e <= EMAX we test every admissible f in that window.
# MODE 'all' tests every admissible f; MODE 'sieve' tests only f in the class mod 420 allowed by (A),(B) of
# n1_fixed_sieve.py (necessary conditions), which is much faster.  Prints every pair passing the divisibility.
import sys
from math import gcd
import gmpy2
from gmpy2 import mpz
sys.set_int_max_str_digits(0)
N1 = int(sys.argv[1]); EMAX = int(sys.argv[2]); MODE = sys.argv[3]
K2 = mpz(200027 * 3906945)
from n1_fixed_sieve import classes
cls = {}
if MODE == 'sieve':
    for e0, f0 in classes(N1): cls.setdefault(e0, set()).add(f0)
def adm_f(f): return gcd(f + 1, 105) == 1 and f % 316 != 315
tests = 0; hits = []
x = mpz(317)**5          # e = 4
e = 4
while e <= EMAX:
    if e % 3 != 2:
        Wx = N1 * x * (x - 1) + K2
        ymax = Wx - x + 1
        allowed = cls.get(e % 1260, set()) if MODE == 'sieve' else None
        f = 1; y = mpz(631)**2
        while y <= ymax:
            if adm_f(f) and (allowed is None or (f % 420) in allowed):
                if x <= N1 * y * (y - 1) + K2 - y + 1:
                    tests += 1
                    G = x + y - 1
                    if (N1 * x * y - K2) % G == 0:
                        hits.append((e, f)); print('DIVISIBLE e=%d f=%d' % (e, f), flush=True)
            f += 1; y *= 631
    e += 2; x *= 317 * 317
print('N1=%d EMAX=%d MODE=%s tests=%d divisible_pairs=%d' % (N1, EMAX, MODE, tests, len(hits)))
