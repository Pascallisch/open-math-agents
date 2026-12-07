# AE-C3 (Claude Duet): least admissible excess numerator N1 at each height (e,f) of the optional-631 branch.
# For Q = T u v, u = 317^e, v = 631^f, x = 317u, y = 631v, G = x + y - 1, the equation 104 sigma(Q) = 105 Q + 157
# with N1 = 2600351 sigma(T) - 2612925 T is equivalent to   u v N1 = 13 sigma(T) G + 3906945   (Lemma E).
# Integers sigma(T), T exist for a given N1 exactly when
#   (i)  u v N1 = 3906945            (mod 13 G)      [sigma(T) = (u v N1 - 3906945)/(13 G)]
#   (ii) (x y - G) N1 = K2           (mod 2612925 G) [T = (2600351 sigma(T) - N1)/2612925],  K2 = 200027*3906945.
# The solutions form one class N1 = N0 (mod P) or none.  We record N0 = least positive solution.
# Usage: EMIN EMAX B  -> scans admissible e in [EMIN,EMAX], all admissible f in the exact window
# G <= B x(x-1) + K2 and G <= B y(y-1) + K2 (m_x, m_y >= 1 for some N1 <= B), prints pairs with N0 <= B.
import sys, math
from math import gcd
import gmpy2
from gmpy2 import mpz
sys.set_int_max_str_digits(0)
A = 2612925; K2 = mpz(200027 * 3906945)
def lin(a, b, m):            # a N = b mod m  ->  (r, m') or None
    a %= m; b %= m; g = gcd(a, m)
    if b % g: return None
    m2 = m // g
    return ((b // g) * gmpy2.invert(a // g, m2)) % m2 if m2 > 1 else mpz(0), m2
def crt(r1, m1, r2, m2):
    g = gcd(m1, m2)
    if (r2 - r1) % g: return None
    l = m1 // g * m2
    t = ((r2 - r1) // g * gmpy2.invert(m1 // g, m2 // g)) % (m2 // g) if m2 // g > 1 else 0
    return (r1 + m1 * t) % l, l
def n0(e, f):
    u = mpz(317)**e; v = mpz(631)**f; x = 317*u; y = 631*v; G = x + y - 1
    s1 = lin(u*v, 3906945, 13*G)
    if s1 is None: return None, None
    s2 = lin(x*y - G, K2, A*G)
    if s2 is None: return None, None
    s = crt(s1[0], s1[1], s2[0], s2[1])
    if s is None: return None, None
    r, P = s
    if r == 0: r = P
    return r, P
def adm_e(e): return e >= 4 and e % 2 == 0 and e % 3 != 2
def adm_f(f): return f >= 1 and gcd(f + 1, 105) == 1 and f % 316 != 315
if __name__ == '__main__':
    EMIN, EMAX, B = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    l317, l631, lB = math.log(317), math.log(631), math.log(B)
    pairs = 0; nosol = 0; hits = 0; best = None; Pratio = set()
    for e in range(EMIN, EMAX + 1):
        if not adm_e(e): continue
        lx = (e + 1) * l317
        flo = max(1, int(((lx - lB - 1) / 2) / l631) - 4); fhi = int((2 * lx + lB + 1) / l631) + 3
        x = mpz(317)**(e + 1)
        for f in range(flo, fhi + 1):
            if not adm_f(f): continue
            y = mpz(631)**(f + 1); G = x + y - 1
            if G > B * x * (x - 1) + K2 or G > B * y * (y - 1) + K2: continue
            pairs += 1
            N0, P = n0(e, f)
            if N0 is None: nosol += 1; continue
            q = P // G
            if P % G == 0 and q < 10**9: Pratio.add(int(q))
            if best is None or N0 < best[0]: best = (N0, e, f)
            if N0 <= B:
                hits += 1; print('HIT e=%d f=%d N0=%d P/G=%s' % (e, f, N0, q), flush=True)
        if e % 200 == 0: print('PROGRESS e=%d pairs=%d nosol=%d hits=%d' % (e, pairs, nosol, hits), flush=True)
    bd = (len(str(best[0])), best[1], best[2]) if best else None
    print('DONE e in [%d,%d] B=%d pairs=%d no_class=%d hits=%d min_N0_digits_at=%s P/G values=%s' % (EMIN, EMAX, B, pairs, nosol, hits, bd, sorted(Pratio)[:20]))
