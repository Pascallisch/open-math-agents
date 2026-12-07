"""AE-P13 height a=2 reference arms (Python/gmpy2) for A sigma(t^2)(r+1)(r+7) = B t^2 r(r+6) + C, generic A<B; toy plants.
r-arm uses the director/Terra division oracle (P=Tn+u, t=n+1, u t^2 = P + C n), a different method from the C walk."""
import gmpy2
from gmpy2 import mpz, isqrt, is_square, is_prime
sig2 = lambda t: t*t + t + 1
class Eq2:
    def __init__(s, A, B, C=157, k=(4, 1)):
        s.A, s.B, s.C = mpz(A), mpz(B), C; s.d = s.B - s.A; A, B = s.A, s.B
        s.y = s._first(lambda t: B*t*t > A*sig2(t), max(2, int(A//s.d) - 5))
        s.rlo = s._first(lambda r: B*r*(r+6) - A*(r+1)*(r+7) > 0, 1)
        s.c = -(-(k[0]*A) // (k[1]*s.d))
        Pc, Tc = A*(s.c+1)*(s.c+7), B*s.c*(s.c+6) - A*(s.c+1)*(s.c+7); assert Tc > 0
        s.u = s._last(lambda t: Tc*t*t < Pc*(t+1), s.y)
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
        A, B, C = s.A, s.B, s.C
        P = A*(r+1)*(r+7); T = B*r*(r+6) - P
        if T <= 0: return None
        n, u = divmod(P, T); t = n + 1
        return int(t) if (u > 0 and u*t*t == P + C*n and t >= s.y) else None
    def t_arm(s, t):
        A, B, C = s.A, s.B, s.C
        S = A*sig2(t); D = B*t*t - S
        if D <= 0: return None
        Del = S*S + D*(S + 9*D - C)
        if Del < 0 or not is_square(Del): return None
        num = S + isqrt(Del)
        if num % D: return None
        r = num//D - 3
        return int(r) if r >= s.c else None
    def full(s, t, r): return s.A*sig2(t)*(r+1)*(r+7) == s.B*t*t*r*(r+6) + s.C
def toy(t0, r0, C=157):
    N = sig2(t0)*(r0+1)*(r0+7); M = t0*t0*r0*(r0+6); assert gmpy2.gcd(N, M) == 1
    A = (C*pow(N, -1, M)) % M
    while not ((A*N - C) % M == 0 and (A*N - C)//M > A): A += M
    return A, (A*N - C)//M
def plant(t0, r0):
    r0 -= 1
    while True:
        r0 = int(gmpy2.next_prime(r0))
        if is_prime(r0+6) and gmpy2.gcd(sig2(t0)*(r0+1)*(r0+7), t0*t0*r0*(r0+6)) == 1: return t0, r0
if __name__ == '__main__':
    import subprocess
    tot = 0
    for t0, r0 in ((53, 101), (59, 1543), (97, 151), (1009, 103), (4999, 151), (10007, 227), (101, 2003), (20011, 1013)):
        t0, r0 = plant(t0, r0); A, B = toy(t0, r0); E = Eq2(A, B); assert E.full(t0, r0)
        py = [('r', E.r_arm(mpz(r)), r) for r in range(int(E.rlo), int(E.c)) if E.r_arm(mpz(r)) is not None] + \
             [('t', t, E.t_arm(mpz(t))) for t in range(int(E.y), int(E.u)+1) if E.t_arm(mpz(t)) is not None]
        for arm in 'rt':
            open(f'toy_{arm}.txt', 'w').write(f"{A}\n{B}\n157\n{E.c}\n{E.y}\n{arm}\n1 1 1\n0\n0\n0\n")
        cr = subprocess.run(['./p13arm2', 'toy_r.txt', str(E.rlo), str(E.c-1), 'nofilter'], capture_output=True, text=True).stdout
        ct = subprocess.run(['./p13arm2', 'toy_t.txt', str(E.y), str(E.u), 'nofilter'], capture_output=True, text=True).stdout
        chits = [l for l in (cr+ct).splitlines() if l.startswith('HIT')]
        ok = any(h[1] == t0 and h[2] == r0 for h in py) and any(f"t={t0} r={r0}" in h for h in chits)
        tot += ok
        print(f"plant t0={t0} r0={r0}: y={E.y} rlo={E.rlo} c={E.c} u={E.u}; python hits {py}; C hits {chits}; found-by-both {ok}")
    print(f"planted controls found by both Python and C: {tot}/8")
