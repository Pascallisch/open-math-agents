# AE-C8 pair lemma (Claude Duet).  Two repeated bases x != y (odd primes) with outputs d_x^eps_x L^j and d_y^eps_y L^j
# of the SAME power j give F_x(a) = F_y(b), where F_x(a) = Phi_a(x)/a^eps (a = d_x odd prime, eps = 1 iff a | x - 1).
# This script proves F_x(a) != F_y(b) for all odd primes a, b, for every pair of odd primes x < y < P:
#   small part: a | x - 1 or b | y - 1 (finitely many a, b): compare exactly (the other exponent is fixed by size).
#   main part (eps = 0 on both sides, a, b >= K): mod x^K, (x^a - 1)/(x - 1) = -1/(x - 1), so y^b = c_y mod x^K with
#   c_y = 1 - (y - 1)/(x - 1); no solution -> done, else b = beta (mod M_b = ord_{x^K}(y)).  Likewise a = alpha (mod M_a).
#   Then every prime p | gcd(x^M_a - 1, y^M_b - 1), p not dividing (x-1)(y-1), gives a test of
#   (x^alpha - 1)/(x - 1) = (y^beta - 1)/(y - 1) (mod p).  One failing test excludes the pair.
import sys
from math import gcd
from sympy import primerange, n_order, discrete_log, factorint, isprime
def dlog(m, target, base):
    try: return discrete_log(m, target, base)
    except ValueError: return None
def F(x, a):
    v = (x**a - 1) // (x - 1)
    return v // a if (x - 1) % a == 0 else v
def small_part(x, y, AMAX=4000):
    """exact comparison when a | x-1 or b | y-1 (eps = 1 on that side)"""
    for (u, v) in ((x, y), (y, x)):
        for a in [p for p in factorint(u - 1) if p > 2]:
            T = F(u, a)
            # find b with F(v, b) = T: F(v, b) increasing in b; scan odd primes b while value <= T
            for b in primerange(3, AMAX):
                Fv = F(v, b)
                if Fv == T: return ('SOLUTION', u, a, v, b)
                if (v**b - 1) // (v - 1) > T * b: break
    return None
def main_part(x, y, K):
    mx, my = x**K, y**K
    cy = (1 - (y - 1) * pow(x - 1, -1, mx)) % mx      # y^b = cy mod x^K
    cx = (1 - (x - 1) * pow(y - 1, -1, my)) % my      # x^a = cx mod y^K
    if cy % x == 0 or cx % y == 0: return 'unit'
    b0 = dlog(mx, cy, y); a0 = dlog(my, cx, x)
    if b0 is None or a0 is None: return 'dlog'
    Mb = n_order(y, mx); Ma = n_order(x, my)
    g = gcd(pow(x, Ma) - 1, pow(y, Mb) - 1)
    tested = 0
    for p in primerange(3, 200000):
        if g % p: continue
        if (x - 1) % p == 0 or (y - 1) % p == 0: continue
        tested += 1
        lhs = (pow(x, a0, p) - 1) * pow(x - 1, -1, p) % p
        rhs = (pow(y, b0, p) - 1) * pow(y - 1, -1, p) % p
        if lhs != rhs: return 'p=%d' % p
    return None
if __name__ == '__main__':
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    pr = list(primerange(3, P)); ok = 0; open_ = []
    for i, x in enumerate(pr):
        for y in pr[i + 1:]:
            s = small_part(x, y)
            if s: open_.append((x, y, s)); continue
            how = None
            for K in (2, 3, 4):
                how = main_part(x, y, K)
                if how: break
            if how: ok += 1
            else: open_.append((x, y, 'no covering at K<=4'))
    print('pairs of odd primes below %d: %d excluded, open: %s' % (P, ok, open_))
