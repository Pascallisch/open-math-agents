"""Excess-22 construction N = 3 * 5^4 * 11^c * prod(q_i^2), c in {2, 6}, k fresh primes q_i > 22.

sigma(N) = 2N + 22  <=>  K * prod(q^2+q+1) = L * prod(q^2) + 1, with
  K = 142 * sigma(11^c),  L = 1875 * 11^(c-1)
(divide by 22, using sigma(3)=4, sigma(5^4)=781=11*71).

A solution is weird: the proper divisors sum to N+22, and the divisors <= 22 of N
are 1,3,5,11,15, no subset of which sums to 22 (checked in weird_check()).

Exact search: primes q_1 < ... < q_k (all > 22, not 3,5,11) chosen in increasing
order. With P1 = K*prod(chosen q^2+q+1), P2 = L*prod(chosen q^2) and R = P2/P1,
the remaining factors X1/X2 = prod (q^2+q+1)/q^2 must satisfy
  R < X1/X2 = R + 1/(P1*X2).
  * next prime q needs  P1*(q^2+q+1)^r > P2*q^(2r)   (r remaining, all >= q)  [upper bound]
  * and, if r >= 2,     P1*(q^2+q+1) - P2*q^2 < 1                            [lower bound]
  * r = 1: (P2-P1) q^2 - P1 q - (P1-1) = 0 is solved exactly.
Penultimate primes beyond CAP are not enumerated; such intervals are printed as UNTESTED.

  python3 search22.py c k [CAP]       |  python3 search22.py control
"""
import sys
from math import isqrt
from sympy import nextprime, isprime, primerange, factorint

def sigma_pp(p, e): return (p**(e + 1) - 1) // (p - 1)

def KL(c): return 142 * sigma_pp(11, c), 1875 * 11**(c - 1)

def last_prime(P1, P2):
    a, b, cc = P2 - P1, P1, P1 - 1          # a q^2 - b q - cc = 0
    if a <= 0: return None
    disc = b * b + 4 * a * cc
    s = isqrt(disc)
    if s * s != disc or (b + s) % (2 * a): return None
    return (b + s) // (2 * a)

def ok_prime(q): return q > 22 and q not in (3, 5, 11)

def search(K, L, k, cap, out, untested, stats, start=23):
    def rec(chosen, P1, P2):
        r = k - len(chosen)
        last = chosen[-1] if chosen else start - 1
        if r == 1:
            q = last_prime(P1, P2)
            stats['last'] += 1
            if q and q > last and ok_prime(q) and isprime(q):
                out.append(tuple(chosen) + (q,))
            return
        q = nextprime(last)
        # lower bound: P1(q^2+q+1) - P2 q^2 < 1  (f(q) must leave room)
        while P1 * (q*q + q + 1) - P2 * q * q >= 1:
            q = nextprime(q)
        if r == 2:
            # upper bound: P1 (q^2+q+1)^2 > P2 q^4 ; find hi by bisection on integers
            lo_q = q
            def feas(x): return P1 * (x*x + x + 1)**2 > P2 * x**4
            if not feas(lo_q): return
            hi = lo_q
            while feas(2 * hi): hi *= 2
            a, b = hi, 2 * hi            # feas(a) true, feas(b) false
            while b - a > 1:
                m = (a + b) // 2
                if feas(m): a = m
                else: b = m
            hi = a
            top = min(hi, cap)
            for p in primerange(lo_q, top + 1):
                if not ok_prime(p): continue
                stats['pen'] += 1
                rec(chosen + [p], P1 * (p*p + p + 1), P2 * p * p)
            if hi > cap:
                untested.append((tuple(chosen), max(lo_q, cap + 1), hi))
            return
        while P1 * (q*q + q + 1)**r > P2 * q**(2*r):
            if ok_prime(q):
                rec(chosen + [q], P1 * (q*q + q + 1), P2 * q * q)
            q = nextprime(q)
    rec([], K, L)

def weird_check(c, qs):
    N = 3 * 5**4 * 11**c
    for q in qs: N *= q * q
    S = 4 * 781 * sigma_pp(11, c)
    for q in qs: S *= q * q + q + 1
    small = [d for d in range(1, 23) if N % d == 0]
    sums = {0}
    for d in small: sums |= {s + d for s in sums}
    return N, S, S - 2 * N, small, (22 in sums)

def control(qs=(23, 29, 31)):
    # Plant qs: choose K, L > 0 with K*X1 - L*X2 = 1 exactly.
    X1 = X2 = 1
    for q in qs: X1 *= q*q + q + 1; X2 *= q*q
    # solve K X1 - L X2 = 1 by extended Euclid
    def eg(a, b):
        if b == 0: return a, 1, 0
        g, x, y = eg(b, a % b); return g, y, x - (a // b) * y
    g, x, y = eg(X1, X2); assert g == 1
    K, L = x % X2, None
    L = (K * X1 - 1) // X2
    assert K * X1 - L * X2 == 1 and K > 0 and L > 0
    out, unt, st = [], [], {'last': 0, 'pen': 0}
    search(K, L, len(qs), 10**7, out, unt, st)
    print("control K=%d L=%d found=%s untested=%s" % (K, L, out, unt))
    assert qs in out
    print("CONTROL OK")

if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); control((23, 29, 31, 37)); control((29, 41, 43, 59, 61)); sys.exit()
    c, k = int(sys.argv[1]), int(sys.argv[2])
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 10**7
    K, L = KL(c)
    out, unt, st = [], [], {'last': 0, 'pen': 0}
    search(K, L, k, cap, out, unt, st)
    for qs in out:
        N, S, E, small, rep = weird_check(c, qs)
        print("SOLUTION c=%d qs=%s sigma(N)-2N=%d small_divisors=%s 22_representable=%s" % (c, qs, E, small, rep))
    print("c=%d k=%d K=%d L=%d cap=%d penultimate_primes_tested=%d last_solves=%d solutions=%d untested_intervals=%d"
          % (c, k, K, L, cap, st['pen'], st['last'], len(out), len(unt)))
    for u in unt[:50]: print("UNTESTED prefix=%s penultimate_prime_in=[%d,%d]" % u)
    if len(unt) > 50: print("... %d more UNTESTED intervals" % (len(unt) - 50))
