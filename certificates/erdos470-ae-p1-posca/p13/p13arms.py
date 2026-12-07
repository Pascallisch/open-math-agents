"""AE-P13 exact arm solvers for A sigma(t^3)(r+1)(r+7) = B t^3 r(r+6) + C (C=157), generic A<B; planted toy controls; benchmark; light shards."""
import sys, time, random
import gmpy2
from gmpy2 import mpz, isqrt, is_square, is_prime
sig3 = lambda t: (t+1)*(t*t+t*0+1) if False else (t+1)*(t*t+1)
class Eq:
    def __init__(s, A, B, C=157, k=(5, 2)):
        s.A, s.B, s.C = mpz(A), mpz(B), C; s.d = s.B - s.A
        A, B = s.A, s.B
        ft = lambda t: B*t**3 > A*sig3(t)
        s.y = s._first(ft, max(2, int(A//s.d) - 5))
        s.rlo = s._first(lambda r: B*r*(r+6) - A*(r+1)*(r+7) > 0, 1)
        s.c = -(-(k[0]*A) // (k[1]*s.d))
        Pc, Tc = A*(s.c+1)*(s.c+7), B*s.c*(s.c+6) - A*(s.c+1)*(s.c+7)
        assert Tc > 0
        s.u = s._last(lambda t: Tc*t**3 < Pc*(t*t+t+1), s.y)
    @staticmethod
    def _first(pred, lo):
        lo = mpz(lo)
        if pred(lo): 
            while lo > 1 and pred(lo-1): lo -= 1
            return lo
        hi = lo + 1
        while not pred(hi): hi = lo + 2*(hi-lo)
        while lo + 1 < hi:
            m = (lo+hi)//2
            if pred(m): hi = m
            else: lo = m
        return hi
    @staticmethod
    def _last(pred, lo):
        lo = mpz(lo); assert pred(lo); hi = lo + 1
        while pred(hi): hi = lo + 2*(hi-lo)
        while lo + 1 < hi:
            m = (lo+hi)//2
            if pred(m): lo = m
            else: hi = m
        return lo
    def r_arm(s, r):
        """r fixed (rlo <= r < c): unique t >= y with T t^3 - P(t^2+t+1) + C = 0."""
        A, B, C = s.A, s.B, s.C
        P = A*(r+1)*(r+7); T = B*r*(r+6) - P
        t = max(P//T, s.y)
        f = lambda t: T*t**3 - P*(t*t+t+1) + C
        while f(t) > 0 and t > s.y: t -= 1
        while f(t+1) <= 0: t += 1
        return int(t) if (t >= s.y and f(t) == 0) else None
    def t_arm(s, t):
        """t fixed (y <= t <= u): (Dx-S)^2 = S^2 + D(S+9D-C), x=r+3, r >= c."""
        A, B, C = s.A, s.B, s.C
        S = A*sig3(t); D = B*t**3 - S
        Del = S*S + D*(S + 9*D - C)
        if not is_square(Del): return None
        num = S + isqrt(Del)
        if num % D: return None
        r = num//D - 3
        return int(r) if r >= s.c else None
    def full(s, t, r):
        return s.A*sig3(t)*(r+1)*(r+7) == s.B*t**3*r*(r+6) + s.C
def physical(t, r, H=None):
    return is_prime(t) and is_prime(r) and is_prime(r+6) and len({t, r, r+6}) == 3
def toy(t0, r0, C=157):
    N = sig3(t0)*(r0+1)*(r0+7); M = t0**3*r0*(r0+6)
    assert gmpy2.gcd(N, M) == 1
    A = (C*pow(N, -1, M)) % M
    while True:
        if (A*N - C) % M == 0 and (A*N - C)//M > A: break
        A += M
    B = (A*N - C)//M
    return A, B
def controls():
    out = []
    for t0, r0 in ((53, 101), (59, 1543), (97, 151), (1009, 101), (4999, 151), (10007, 227)):
        r0 -= 1
        while True:
            r0 = int(gmpy2.next_prime(r0))
            if is_prime(r0+6) and gmpy2.gcd(sig3(t0)*(r0+1)*(r0+7), t0**3*r0*(r0+6)) == 1: break
        A, B = toy(t0, r0); E = Eq(A, B)
        assert E.full(t0, r0)
        hits = []
        for r in range(int(E.rlo), int(E.c)):
            t = E.r_arm(mpz(r))
            if t is not None: hits.append(('r-arm', t, r))
        for t in range(int(E.y), int(E.u)+1):
            r = E.t_arm(mpz(t))
            if r is not None: hits.append(('t-arm', t, r))
        found = [h for h in hits if (h[1], h[2]) == (t0, r0)]
        out.append((t0, r0, int(E.y), int(E.rlo), int(E.c), int(E.u), found, len(hits)))
        print(f"planted t0={t0} r0={r0}: y={E.y} rlo={E.rlo} c={E.c} u={E.u} -> found {found} (all integer hits {len(hits)})", flush=True)
        assert len(found) == 1
    print("planted controls passed:", len(out))
if __name__ == '__main__':
    controls()
