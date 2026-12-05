"""P2-A fast exact solver (Posca, Team Existence).  N = y p^a q^b, y odd deficient square, P0 < p < q primes not
dividing y, sigma(N) - 2N = E.  With A = sigma(y) sigma(p^a), B = 2 y p^a (B > A needed: y p^a deficient),
multiplying by (q-1):
        q^b * (B - (B - A) q) = A + E (q - 1)                       (*)
  b = 1:  (B-A) q^2 - (B-E) q + (A-E) = 0     -> integer roots solved exactly.
  b >= 2: T := B - (B-A) q >= 1 and T = (A + E(q-1))/q^b <= (A + E q)/q^2 < (A + E qhi)/p^2 =: Tmax, so
          q in [ceil((B - Tmax)/(B-A)), floor((B-1)/(B-A))]  (a window of width ~1/q for small E); every q in it
          is tested exactly in (*) for all b >= 2.
  a:  for fixed (p, q) the pair identity (C X - s q)(C Y - s p) = M (see p2a_pairs.py) with C >= 1 gives
      p^a <= |M| + s q <= s + E p q + s^2 p q + s q  (q <= qmax); we loop a up to that bound (amax per p).
  p:  P0 < p <= p* where p* = last p with some admissible q > p (bisection, as in p2a_pairs.py).
Every solution is re-verified from the factorization.

  python3 p2a_fast.py y E1,E2 P0           |  python3 p2a_fast.py control
"""
import sys
from math import isqrt
from sympy import primerange, isprime, divisor_sigma, factorint, nextprime
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
def ceil_div(a, b): return -((-a) // b)
def cell(y, s, yf, p, a, E, wcap, st, sols):
    """all (q, b), q > p prime not dividing y, b >= 1, solving (*) for this (p, a, E)."""
    X = p**a; A = s * sig(p, a); B = 2 * y * X
    if B <= A: return
    st['cells'] = st.get('cells', 0) + 1
    a2, b2, c2 = B - A, -(B - E), A - E                   # b = 1
    disc = b2 * b2 - 4 * a2 * c2
    if disc >= 0:
        r = isqrt(disc)
        if r * r == disc:
            for num in (-b2 + r, -b2 - r):
                if num > 0 and num % (2 * a2) == 0:
                    q = num // (2 * a2)
                    if q > p and q not in yf and isprime(q): sols.append((p, a, q, 1, E))
    qhi = (B - 1) // (B - A)                               # b >= 2
    Tmax = (A + E * qhi) // (p * p) + 1
    qlo = max(p + 1, ceil_div(B - Tmax, B - A))
    if qhi - qlo > wcap: st['wide'] = st.get('wide', 0) + 1; print(f"WIDE p={p} a={a} E={E} q in [{qlo},{qhi}] truncated", flush=True); qhi = qlo + wcap
    for q in range(qlo, qhi + 1):
        T = B - (B - A) * q
        if T < 1: continue
        st['qcand'] = st.get('qcand', 0) + 1
        rhs = A + E * (q - 1)
        if rhs % T: continue
        Z = rhs // T; b = 0
        while Z % q == 0: Z //= q; b += 1
        if Z == 1 and b >= 2 and q not in yf and isprime(q): sols.append((p, a, q, b, E))
def solve_y(y, Es, P0, log=None, wcap=10**6, pcap=None):
    s = int(divisor_sigma(y)); D = 2 * y - s
    if D <= 0: return {'status': 'not deficient'}, []
    yf = factorint(y)
    if D * (P0 + 1) <= 2 * y: return {'status': 'UNBOUNDED (D p <= 2y at p=P0+1)'}, []
    qmaxf = lambda p: (2 * y * (p - 1)) // (D * p - 2 * y) + 1
    lo, hi = P0 + 1, P0 + 2
    if qmaxf(lo) <= lo: return {'status': 'empty', 'pstar': P0, 'cells': 0, 'qcand': 0}, []
    while qmaxf(hi) > hi: lo, hi = hi, 2 * hi
    while hi - lo > 1:
        m = (lo + hi) // 2
        if qmaxf(m) > m: lo = m
        else: hi = m
    pstar = lo
    ptop = pstar if pcap is None else min(pstar, pcap)
    st = {'status': 'ok' if ptop == pstar else 'TRUNCATED p in (%d,%d]' % (ptop, pstar), 'pstar': pstar, 'cells': 0, 'qcand': 0, 'wide': 0}; sols = []
    for p in primerange(P0 + 1, ptop + 1):
        if p in yf: continue
        qmax = qmaxf(p)
        for E in Es:
            Xb = s + E * p * qmax + s * s * p * qmax + s * qmax
            X = p; a = 1
            while X <= Xb:
                cell(y, s, yf, p, a, E, wcap, st, sols)
                X *= p; a += 1
    out = []
    for (p, a, q, b, E) in sols:
        N = y * p**a * q**b; S = s * sig(p, a) * sig(q, b); out.append((p, a, q, b, E, S - 2 * N, N, S))
        if log: log(f"SOLUTION y={y} p={p}^{a} q={q}^{b} E_target={E} sigma(N)-2N={S-2*N} N={N} sigma={S}")
    return st, out
def control():
    """planted: actual excess E0 of y p^a q^b for chosen (p,a,q,b); the same cell() code must recover (q, b)."""
    y = 6864928560158761802717678770130889; s = int(divisor_sigma(y)); yf = factorint(y)
    for (p, a, q, b) in [(524309, 1, 600011, 1), (524309, 2, 524341, 1), (530017, 1, 560017, 3), (524309, 1, 524341, 2)]:
        p = nextprime(p - 1); q = nextprime(q - 1)
        E0 = s * sig(p, a) * sig(q, b) - 2 * y * p**a * q**b
        st, sols = {}, []
        cell(y, s, yf, p, a, E0, 10**7, st, sols)
        print("control", p, a, q, b, "E0 =", E0, "found", sols and [x[:4] for x in sols], st)
        assert (p, a, q, b, E0) in sols
    print("CONTROL OK")
if __name__ == '__main__':
    if sys.argv[1] == 'control': control(); sys.exit()
    y = int(sys.argv[1]); Es = [int(e) for e in sys.argv[2].split(',')]; P0 = int(sys.argv[3])
    st, out = solve_y(y, Es, P0, log=lambda m: print(m, flush=True))
    print(f"DONE y={y} E={Es} P0={P0} {st} solutions={len(out)}", flush=True)
