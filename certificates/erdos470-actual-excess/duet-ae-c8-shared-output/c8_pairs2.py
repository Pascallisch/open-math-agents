# AE-C8 pair lemma, version 2 (Claude Duet): sieve over (a mod A, b mod B).
# Claim checked for a pair of odd primes x < y: F_x(a) != F_y(b) for all odd primes a, b, where
# F_x(a) = Phi_a(x)/a^eps (eps = 1 iff a | x - 1).  Equal outputs F_x(a) = F_y(b) = L^j is what two bases with the same
# power j of the shared prime L would need (C7.4 generalised).
# Step 1 (direct): every odd prime a <= SMALL on either side: compute F_x(a), find the unique candidate b by size, compare.
# Step 2 (sieve, a, b > SMALL, so eps = 0 and a, b are units modulo any SMALL-smooth modulus):
#   mod x^K: y^b = 1 - (y-1)/(x-1);  mod y^K: x^a = 1 - (x-1)/(y-1)  -> one class (alpha mod A, beta mod B).
#   then primes p (not dividing x y (x-1)(y-1)) whose orders of x and y are SMALL-smooth: lift classes to
#   lcm moduli, keep alpha, beta coprime to the moduli, and keep those with (x^alpha-1)/(x-1) = (y^beta-1)/(y-1) mod p.
#   Empty class set = pair excluded.
import sys
from math import gcd, lcm
from sympy import primerange, n_order, discrete_log, factorint, isprime
SMALL = 200
def F(x, a):
    v = (x**a - 1) // (x - 1)
    return v // a if (x - 1) % a == 0 else v
def smooth(n, B=SMALL): return all(q <= B for q in factorint(n))
def direct(x, y):
    for (u, v) in ((x, y), (y, x)):
        for a in primerange(3, SMALL + 1):
            T = F(u, a)
            for b in primerange(3, 10**6):
                if (v**b - 1) // (v - 1) > T * b: break
                if F(v, b) == T: return (u, a, v, b)
    return None
def sieve(x, y, K=2, PMAX=20000, CAP=200000):
    mx, my = x**K, y**K
    cy = (1 - (y - 1) * pow(x - 1, -1, mx)) % mx
    cx = (1 - (x - 1) * pow(y - 1, -1, my)) % my
    if cy % x == 0 or cx % y == 0: return 'unit', 0
    try: b0 = discrete_log(mx, cy, y); a0 = discrete_log(my, cx, x)
    except ValueError: return 'dlog', 0
    A, B = n_order(x, my), n_order(y, mx)
    cls = {(a0 % A, b0 % B)}
    cls = {(al, be) for al, be in cls if gcd(al, A) == 1 and gcd(be, B) == 1}
    used = 0
    for p in primerange(3, PMAX):
        if not cls: return 'p<=%d' % p, used
        if (x * y * (x - 1) * (y - 1)) % p == 0: continue
        ox, oy = n_order(x, p), n_order(y, p)
        if not (smooth(ox) and smooth(oy)): continue
        A2, B2 = lcm(A, ox), lcm(B, oy)
        if len(cls) * (A2 // A) * (B2 // B) > CAP: continue
        ix, iy = pow(x - 1, -1, p), pow(y - 1, -1, p)
        new = set()
        for al, be in cls:
            for k in range(A2 // A):
                a2 = al + k * A
                if gcd(a2, A2) != 1: continue
                lhs = (pow(x, a2, p) - 1) * ix % p
                for l in range(B2 // B):
                    b2 = be + l * B
                    if gcd(b2, B2) != 1: continue
                    if lhs == (pow(y, b2, p) - 1) * iy % p: new.add((a2, b2))
        cls, A, B = new, A2, B2; used += 1
    return (None if cls else 'end'), used
if __name__ == '__main__':
    lo, P = int(sys.argv[1]), int(sys.argv[2])
    pr = list(primerange(3, P)); res = []
    for i, x in enumerate(pr):
        for y in pr[i + 1:]:
            if y < lo: continue
            d = direct(x, y)
            if d: res.append((x, y, 'SOLUTION', d)); print(x, y, 'SOLUTION', d, flush=True); continue
            how, used = None, 0
            for K in (2, 3):
                how, used = sieve(x, y, K)
                if how: break
            res.append((x, y, how, used)); print(x, y, how, used, flush=True)
