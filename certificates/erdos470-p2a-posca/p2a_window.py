"""P2-A window solver (Posca): same problem as p2a_fast.py, much faster, still exact.

For fixed y, p (P0 < p <= p*), E: let u_a = sigma(y) sigma(p^a) / (2 y p^a), B_a = 2 y p^a, A_a = u_a B_a.
Any solution (a, q, b) with B_a > A_a satisfies (*) q^b T = A + E(q-1), T = B - (B-A) q >= 1, so
   upper:  q < B_a/(B_a - A_a) = 1/(1-u_a) <= 1/(1-u_amax)   (u_a increases in a; amax = sup of a with u_a < 1,
           u_inf = sigma(y)/(2y) * p/(p-1) if < 1)
   lower:  T <= (A + E q)/q (b >= 1)  =>  q (1-u_a) >= 1 - u_a/q - E/B_a > 1 - 1/p - E/B_1  (q > p, B_a >= B_1)
           =>  q > (1 - 1/p - E/B_1) / (1 - u_1)                       (1-u_a <= 1-u_1)
So every solution with this p, ANY a >= 1 and ANY b >= 1, has q in the exact rational window
   (Lq, Uq) = ((1 - 1/p - E/B_1)/(1 - u_1), 1/(1 - u_sup)),  intersected with (p, qmax(p)].
The window has width about (q/p)^2 + q/p < 6 here.  Each prime q in it is passed to p2a_pairs.solve_pair, which
solves (C X - s q)(C Y - s p) = M exactly for ALL exponent pairs (a, b).  If a window is wider than WMAX the p is
handled per exponent a (window (1-1/p-E/B_a)/(1-u_a) < q < 1/(1-u_a), counted 'per_a'); only a per-a window
wider than WMAX falls back to p2a_fast.cell ('fallback').
"""
import sys
from fractions import Fraction as Fr
from sympy import primerange, isprime, divisor_sigma, factorint
from p2a_pairs import solve_pair
import p2a_fast
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
_PT = bytearray()
def _sieve(lim):
    t = bytearray([1]) * lim; t[0:2] = b"\x00\x00"
    for i in range(2, int(lim**0.5) + 1):
        if t[i]: t[i*i::i] = bytes(len(range(i*i, lim, i)))
    return t
def is_p(n):
    """primality by a cached Eratosthenes table up to 6*10^7, sympy.isprime beyond."""
    global _PT
    if n >= 6 * 10**7: return isprime(n)
    if n >= len(_PT): _PT = _sieve(min(6 * 10**7, max(4 * 10**6, 2 * n)))
    return _PT[n] == 1
WMAX = 1000          # per-a window width above which p2a_fast.cell is used
UNION_WMAX = 1000    # union window width above which the per-a windows are used
def solve_y(y, Es, P0, pcap=None, plist=None, s_override=None):
    s = int(divisor_sigma(y)) if s_override is None else s_override
    D = 2 * y - s; yf = factorint(y) if s_override is None else {}
    if D <= 0: return {'status': 'not deficient'}, []
    if D * (P0 + 1) <= 2 * y: return {'status': 'UNBOUNDED (D p <= 2y at p=P0+1)'}, []
    qmaxf = lambda p: (2 * y * (p - 1)) // (D * p - 2 * y) + 1
    lo, hi = P0 + 1, P0 + 2
    if qmaxf(lo) <= lo: return {'status': 'empty', 'pstar': P0, 'qcand': 0}, []
    while qmaxf(hi) > hi: lo, hi = hi, 2 * hi
    while hi - lo > 1:
        m = (lo + hi) // 2
        if qmaxf(m) > m: lo = m
        else: hi = m
    pstar = lo; ptop = pstar if pcap is None else min(pstar, pcap)
    st = {'status': 'ok' if ptop == pstar else 'TRUNCATED p in (%d,%d]' % (ptop, pstar), 'pstar': pstar,
          'primes': 0, 'qcand': 0, 'fallback': 0}
    sols = []; r = Fr(s, 2 * y)
    ps = plist if plist is not None else primerange(P0 + 1, ptop + 1)
    for p in ps:
        if p in yf: continue
        st['primes'] += 1
        qmax = qmaxf(p)
        u1 = r * Fr(p + 1, p)
        if u1 >= 1: continue                       # y p abundant: no a works (u_a >= u_1)
        uinf = r * Fr(p, p - 1)
        if uinf < 1: usup = uinf
        else:                                      # largest a with u_a < 1
            a = 1
            while r * Fr(sig(p, a + 1), p**(a + 1)) < 1: a += 1
            usup = r * Fr(sig(p, a), p**a)
        Uq = 1 / (1 - usup)
        for E in Es:
            B1 = 2 * y * p
            # a = 1 alone: q in ((1 - 1/p - E/B_1)/(1-u_1), 1/(1-u_1)); test (*) directly for a = 1, all b >= 1
            A1 = s * (p + 1); U1 = 1 / (1 - u1)
            lo1 = max(p + 1, int((1 - Fr(1, p) - Fr(E, B1)) / (1 - u1)) + 1)
            hi1 = min(qmax, -((-U1.numerator) // U1.denominator))
            if hi1 - lo1 > WMAX: st['fallback'] += 1; p2a_fast.cell(y, s, yf, p, 1, E, 10**6, st, sols)
            else:
                for q in range(lo1, hi1 + 1):
                    T = B1 - (B1 - A1) * q
                    if T < 1: continue
                    rhs = A1 + E * (q - 1)
                    if rhs % T: continue
                    Z = rhs // T; b = 0
                    while Z % q == 0: Z //= q; b += 1
                    if Z == 1 and b >= 1 and q not in yf and isprime(q): sols.append((p, 1, q, b, E))
            # a >= 2: union window with u_2 (same derivation; u_a >= u_2, B_a >= B_2)
            u2 = r * Fr(sig(p, 2), p * p)
            if u2 >= 1: continue
            B2 = 2 * y * p * p
            Lq = (1 - Fr(1, p) - Fr(E, B2)) / (1 - u2)
            qlo = max(p + 1, int(Lq) + 1)
            qhi = min(qmax, -((-Uq.numerator) // Uq.denominator))
            if qhi - qlo > UNION_WMAX:
                # u_sup ~ 1 (y p^a turns abundant at a = amax+1): use the per-a window instead.
                # For fixed a with u_a < 1:  q in ((1 - 1/p - E/B_a)/(1-u_a), 1/(1-u_a))  (same derivation, no union),
                # width ~ q/p; each q is tested directly in (*) for this a and every b >= 1.
                st['per_a'] = st.get('per_a', 0) + 1
                a = 2; X = p * p; Xb = s + E * p * qmax + s * s * p * qmax + s * qmax   # pair-identity exponent bound
                while X <= Xb:
                    ua = r * Fr(sig(p, a), X)
                    if ua >= 1: break
                    A = s * sig(p, a); B = 2 * y * X
                    La = (1 - Fr(1, p) - Fr(E, B)) / (1 - ua); Ua = 1 / (1 - ua)
                    lo_a = max(p + 1, int(La) + 1); hi_a = min(qmax, -((-Ua.numerator) // Ua.denominator))
                    if hi_a - lo_a > WMAX:
                        st['fallback'] += 1; p2a_fast.cell(y, s, yf, p, a, E, 10**6, st, sols)
                    else:
                        for q in range(lo_a, hi_a + 1):
                            T = B - (B - A) * q
                            if T < 1: continue
                            rhs = A + E * (q - 1)
                            if rhs % T: continue
                            Z = rhs // T; b = 0
                            while Z % q == 0: Z //= q; b += 1
                            if Z == 1 and b >= 1 and q not in yf and isprime(q): sols.append((p, a, q, b, E))
                    a += 1; X *= p
                continue
            for q in range(qlo, qhi + 1):
                if q in yf or not is_p(q): continue
                st['qcand'] += 1
                status, out = solve_pair(y, s, D, p, q, E)
                for a, b in out: sols.append((p, a, q, b, E))
    res = []
    for (p, a, q, b, E) in sols:
        N = y * p**a * q**b; S = s * sig(p, a) * sig(q, b); res.append((p, a, q, b, E, S - 2 * N, N, S))
    return st, res
def control():
    y = 6864928560158761802717678770130889; s = int(divisor_sigma(y))
    from sympy import nextprime
    for (p, a, q, b) in [(524309, 1, 600011, 1), (524309, 2, 524341, 1), (530017, 1, 560017, 3), (524309, 1, 524341, 2),
                         (524309, 5, 524341, 7)]:
        p = nextprime(p - 1); q = nextprime(q - 1)
        E0 = s * sig(p, a) * sig(q, b) - 2 * y * p**a * q**b
        st, out = solve_y(y, [E0], 524287, plist=[p])
        print("control", p, a, q, b, "E0 =", E0, "found", [o[:4] for o in out], st)
        assert any(o[:4] == (p, a, q, b) and o[5] == E0 for o in out)
    # synthetic small-E controls for the window path: choose (p,a,q,b,E) and y ~ 7e33 with
    # s := (2 y p^a q^b + E) / (sigma(p^a) sigma(q^b)) an integer (s plays sigma(y); the algebra only uses s, y).
    import random
    random.seed(470)
    n = 0
    while n < 40:
        p = nextprime(random.randint(524288, 580000)); q = nextprime(random.randint(p + 1, p + 120000))
        a, b = random.choice([1, 1, 2, 3, 5]), random.choice([1, 1, 2, 4]); E = random.choice([6, 18])
        S2 = sig(p, a) * sig(q, b); X2 = 2 * p**a * q**b
        from math import gcd
        if gcd(X2, S2) != 1: continue
        y0 = (-E * pow(X2, -1, S2)) % S2
        y = y0 + S2 * (7 * 10**33 // S2); ss = (X2 * y + E) // S2
        assert ss * S2 - X2 * y == E
        st, out = solve_y(y, [E], 524287, plist=[p], s_override=ss)
        assert any(o[:4] == (p, a, q, b) and o[5] == E for o in out), (p, a, q, b, E, st, out)
        assert st['fallback'] == 0
        n += 1
    print("synthetic small-E window-path controls: 40/40 recovered (no fallback)")
    # same synthetic cases forced through the per-a path (UNION_WMAX = -1)
    global UNION_WMAX
    keep = UNION_WMAX; UNION_WMAX = -1
    random.seed(470); n = 0
    while n < 40:
        p = nextprime(random.randint(524288, 580000)); q = nextprime(random.randint(p + 1, p + 120000))
        a, b = random.choice([1, 1, 2, 3, 5]), random.choice([1, 1, 2, 4]); E = random.choice([6, 18])
        S2 = sig(p, a) * sig(q, b); X2 = 2 * p**a * q**b
        from math import gcd
        if gcd(X2, S2) != 1: continue
        y0 = (-E * pow(X2, -1, S2)) % S2
        y = y0 + S2 * (7 * 10**33 // S2); ss = (X2 * y + E) // S2
        st, out = solve_y(y, [E], 524287, plist=[p], s_override=ss)
        assert any(o[:4] == (p, a, q, b) and o[5] == E for o in out), (p, a, q, b, E, st, out)
        assert st['fallback'] == 0 and st.get('per_a', 0) >= 1
        n += 1
    UNION_WMAX = keep
    print("synthetic small-E per-a-path controls: 40/40 recovered (no fallback)")
    print("CONTROL OK")
if __name__ == '__main__':
    if sys.argv[1] == 'control': control(); sys.exit()
    y = int(sys.argv[1]); st, out = solve_y(y, [6, 18], 524287)
    for o in out: print("SOLUTION", o)
    print("DONE", y, st, "solutions=", len(out))
