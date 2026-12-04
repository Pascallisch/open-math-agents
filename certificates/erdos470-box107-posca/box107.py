"""Exact bounded search for (p,q) = (107,137), D = 32, E=150 equation 48 sigma(U) = 55 U + 25, U = 107^a 137^b h,
scope (p+q) h <= min(107^a, 137^b) (pair_wheel scope; stage-3 survivors). Phases (own recomputation, pair_wheel3):
  class I : a == 10 (mod 20), b == 15 (mod 20)      class II: a == 14 (mod 20), b == 3 (mod 20)
Box: 1 <= a, b <= 10000  ->  2 * 500 * 500 = 500,000 exponent pairs.
Exact test per pair (z = p^(a+1), w = q^(b+1), M = z + w - 1, P1 = (p-1)(q-1)):
  (I1)  D x y = 48 s M + C P1  =>  M | D z (z-1) + C p q P1   and   M | D w (w-1) + C p q P1      (prefilter, smaller power first)
  then full terminal inversion: 48 M | D x y - C P1, s = (D x y - C P1)/(48 M), h = (48 s p q - D)/(55 P1), (p+q) h <= min(x,y).
  python3 box107.py control | run AMAX
"""
import sys, time
import gmpy2
from gmpy2 import mpz

def test_pair(p, q, a, b, D, C, need_scope=True):
    x = mpz(p) ** a; y = mpz(q) ** b; z = x * p; w = y * q
    M = z + w - 1; P1 = (p - 1) * (q - 1); K = C * p * q * P1
    small, big = (z, w) if z <= w else (w, z)
    T = D * small * (small - 1) + K
    if T % M: return 'prefilter_small'
    T2 = D * big * (big - 1) + K
    if T2 % M: return 'prefilter_big'
    num = D * x * y - C * P1
    if num % (48 * M): return 'integrality_s'
    s = num // (48 * M)
    hn = 48 * s * p * q - D
    if hn % (55 * P1): return 'integrality_h'
    h = hn // (55 * P1)
    if h <= 0: return 'h<=0'
    if need_scope and (p + q) * h > min(x, y): return 'scope'
    return ('SURVIVOR', int(h), int(s))

def control():
    from sympy import divisor_sigma
    p, q = 107, 137
    # planted U = 107^a 137^b h; generic C = 48 sigma(U) - 55 U and its D; recover h exactly from the box loop
    for (a, b, h) in [(3, 2, 151 * 157), (4, 3, 163), (2, 5, 151 * 163 * 167)]:
        U = p ** a * q ** b * h; C = 48 * int(divisor_sigma(U)) - 55 * U
        s = int(divisor_sigma(h)); D = 48 * s * p * q - 55 * (p - 1) * (q - 1) * h
        hits = []
        for aa in range(1, 9):
            for bb in range(1, 9):
                r = test_pair(p, q, aa, bb, D, C, need_scope=False)
                if isinstance(r, tuple): hits.append((aa, bb, r[1], r[2]))
        ok = (a, b, h, s) in hits
        print(f"planted a={a} b={b} h={h} C={C} D={D}: survivors in 8x8 box={hits} recovered={ok}")
        assert ok
    # conflict controls (Team Existence): at a=50 the allowed primes 173, 431 need b == 57 mod 86 and 25 mod 430;
    # at a=54 primes 239, 307 need b == 201 mod 238 and 255 mod 306. Recompute r | h <=> D sigma(x) sigma(y) == 25pq (mod r).
    def geo(p, e, r): return (e + 1) % r if p % r == 1 else (pow(p, e + 1, r) - 1) * pow(p - 1, -1, r) % r
    from sympy import n_order
    from math import gcd
    for a, pr in [(50, (173, 431)), (54, (239, 307))]:
        cl = []
        for r in pr:
            o = int(n_order(q, r)) if q % r != 1 else r
            B = [bb for bb in range(o) if 32 * geo(p, a, r) * geo(q, bb, r) % r == 25 * p * q % r]
            cl.append((r, o, B))
        (r1, o1, B1), (r2, o2, B2) = cl
        conflict = len(B1) == 1 and len(B2) == 1 and (B1[0] - B2[0]) % gcd(o1, o2) != 0
        print(f"conflict control a={a}: {cl} incompatible={conflict}")
        assert conflict
    print("CONTROL OK")

def run(AMAX):
    p, q, D, C = 107, 137, 32, 25
    stats = {}; surv = []; t = time.time(); n = 0
    for (ar, br) in [(10, 15), (14, 3)]:
        for a in range(ar, AMAX + 1, 20):
            for b in range(br, AMAX + 1, 20):
                r = test_pair(p, q, a, b, D, C)
                n += 1
                key = r if isinstance(r, str) else 'SURVIVOR'
                stats[key] = stats.get(key, 0) + 1
                if not isinstance(r, str):
                    surv.append((a, b, r)); print("SURVIVOR", a, b, r, flush=True)
            if a % 1000 in (10, 14): print(f"progress class=({ar},{br}) a={a} pairs={n} {stats} {time.time()-t:.0f}s", flush=True)
    print(f"END AMAX={AMAX} pairs={n} outcome_counts={stats} survivors={len(surv)} secs={time.time()-t:.0f}", flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'control': control()
    else: run(int(sys.argv[2]))
