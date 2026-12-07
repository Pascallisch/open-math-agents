"""AE-P5 open class closure (Posca).  Node: five-singleton prefix H5 (A = alpha sigma(H5), B = beta H5, A < B)
with 947^2 A >= 946^2 B, so s6 is not bounded by the prefix inequality.  ae_two.py covers s6 <= U1, where U1 is
the largest u with A u^3 > B (u-1)^3.  Here: s6 > U1, so the smallest of {s6, X, Y} is X <= U1 < s6.
Unknowns X^a (X <= U1), Y^b (Y > X), singleton s = s6 > max(U1, s5); a, b >= 2.

For fixed X: r_a = A sigma(X^a)/(B X^a) increases to L = AX/(B(X-1)).  rho = L if L < 1, else max r_a over the
finitely many a with r_a < 1 (no a: no solution).  The smaller of {s, Y} is u with rho (u/(u-1))^2 > 1 (strict
for L < 1 since r_a < L), so u <= S_X.
 (i)  s < Y:  s in (max(U1, s5), S_X]: append s to the prefix and run the exact two-repeat terminal for this X
      only (ae_two.terminal with only_X).
 (ii) Y < s:  Y in (X, S_X].  For fixed (X, Y) the singleton is s = (A sx sy - c)/(B z w - A sx sy),
      sx = sigma(X^a), sy = sigma(Y^b), z = X^a, w = Y^b.
      D0 = AXY - B(X-1)(Y-1) (D0 = 0 gives X | Y-1; logged as OPEN_D0).
      1D lemma (fixed a; the fixed-b case is symmetric): P = A sx, Q = B z, G = Q(Y-1) - P Y (G != 0 since Y
        does not divide B z).  s(w) = (P Y w - P - c(Y-1))/(G w + P).
        If G < 0, the denominator is positive only for w < P/(-G): finite.
        If G > 0, s(w) increases strictly (derivative numerator P^2 Y + G P + G c (Y-1) > 0) to P Y/G.
        Let s* be the largest integer < P Y/G.  Test w directly until s(w) >= s*; beyond that only s = s* is
        possible, and w = (c(Y-1) + P(s+1))/(P(s+1)Y - Q s(Y-1)) by exact division.
      D0 < 0: s(a, b) increases in each coordinate to s_inf = AXY/(-D0).  s* = largest integer < s_inf.  Find
        (a1, b1) on the diagonal with s(a1, b1) >= s*.  Corner a >= a1, b >= b1: s = s*, solved by the exact pair
        factorisation.  Strips a < a1 and b < b1: 1D lemma.
      D0 > 0: s > 0 needs B z w > A sx sy, i.e. (D0 z - AY)(D0 w - AX) < R0 = A^2 XY - A D0, so
        z <= (|R0| + AY)/D0 or w <= AX/D0.  Strips: 1D lemma.
Every survivor is re-checked against the original equation.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ae_two as T
from ae_two import sig, nextp, isprime, okS, logp
def oneD(P, Q, Y, c, slo, emit, st):
    """all (b, s), b >= 2, s > slo, P sigma(Y^b)(s+1) = Q Y^b s + c.  Exact; finite."""
    G = Q * (Y - 1) - P * Y
    assert G != 0 and 0 < c < P      # lemma hypothesis (target: c = 157, P = A sigma(.) > 10^40)
    w, b = Y * Y, 2
    def test(w, b):
        num = P * Y * w - P - c * (Y - 1); den = G * w + P
        st['oneD_tests'] += 1
        if den > 0 and num > 0 and num % den == 0:
            s = num // den
            if s > slo: emit(b, s)
    if G < 0:
        while G * w + P > 0: test(w, b); w *= Y; b += 1
        return
    sstar = (P * Y - 1) // G
    while (P * Y * w - P - c * (Y - 1)) < sstar * (G * w + P):
        test(w, b); w *= Y; b += 1
        if b > 100000: raise RuntimeError('oneD loop')
    test(w, b)
    s = sstar
    if s > slo:
        den = P * (s + 1) * Y - Q * s * (Y - 1); num = c * (Y - 1) + P * (s + 1)
        st['oneD_tail'] += 1
        if den > 0 and num % den == 0:
            ww = num // den; bb = logp(ww, Y)
            if bb is not None and bb >= 2: emit(bb, s)
def caseii(A, B, c, X, Y, slo, st, log, tag, found):
    D0 = A * X * Y - B * (X - 1) * (Y - 1)
    if D0 == 0:
        st['OPEN_D0'] += 1; log(f"OPEN_D0 {tag} X={X} Y={Y}"); return
    def emit_a(a):
        def f(b, s): found.add((a, b, s))
        return f
    def emit_b(b):
        def f(a, s): found.add((a, b, s))
        return f
    def strip_a(a):
        z = X**a; oneD(A * sig(X, a), B * z, Y, c, slo, emit_a(a), st)
    def strip_b(b):
        w = Y**b; oneD(A * sig(Y, b), B * w, X, c, slo, emit_b(b), st)
    if D0 > 0:
        R0 = A * A * X * Y - A * D0
        zl = (abs(R0) + A * Y) // D0; wl = (A * X) // D0
        a = 2
        while X**a <= zl: strip_a(a); a += 1
        b = 2
        while Y**b <= wl: strip_b(b); b += 1
        return
    sstar = (A * X * Y - 1) // (-D0)
    if sstar <= slo: st['sinf_low'] += 1; return
    def sval_ge(a, b, t):    # s(a, b) >= t ?
        sx, sy = sig(X, a), sig(Y, b); num = A * sx * sy - c; den = B * X**a * Y**b - A * sx * sy
        return den > 0 and num >= t * den
    k = 2
    while not sval_ge(k, k, sstar):
        k += 1
        if k > 100000: raise RuntimeError('diag')
    for a in range(2, k): strip_a(a)
    for b in range(2, k): strip_b(b)
    st['corner'] += 1
    s = sstar
    if s > slo:
        for a, b in T.pair_solve(A * (s + 1), B * s, c, X, Y, st, log, tag):
            if a >= k and b >= k: found.add((a, b, s))
def node(hs, alpha, beta, c, st, hits, log):
    H = T.H0; Sg = T.S0
    for x in hs: H *= x; Sg *= x + 1
    A, B = alpha * Sg, beta * H
    U1 = nextp(hs[-1])
    while A * U1**3 > B * (U1 - 1)**3: U1 += 1
    U1 -= 1
    slo = max(U1, hs[-1]); used = set(hs) | {p for p, _ in T.BASEFAC}; tag = f"node={hs}"
    st['nodes'] += 1
    X = 947
    while X <= U1:
        if X in used: X = nextp(X); continue
        st['X'] += 1
        num, den = A * X, B * (X - 1)
        if num < den: rho_n, rho_d = num, den
        else:
            best = None; a = 2
            while A * sig(X, a) < B * X**a:
                best = (A * sig(X, a), B * X**a); a += 1
            if best is None: X = nextp(X); continue
            rho_n, rho_d = best
        # S_X: largest u with rho u^2 > (u-1)^2  (>= for safety)
        lo, hi = 2, 4
        while rho_n * hi * hi >= rho_d * (hi - 1)**2: hi *= 2
        while hi - lo > 1:
            m = (lo + hi) // 2
            if rho_n * m * m >= rho_d * (m - 1)**2: lo = m
            else: hi = m
        SX = lo; st['SXmax'] = max(st['SXmax'], SX)
        # (i) s < Y
        s = nextp(slo)
        while s <= SX:
            if okS(s) and s not in used:
                st['i_s'] += 1
                T.terminal(hs + [s], A * (s + 1), B * s, c, st, hits, log, alpha, beta, only_X=X)
            s = nextp(s)
        # (ii) X < Y < s
        Y = nextp(X)
        while Y <= SX:
            if Y not in used:
                st['ii_pairs'] += 1; found = set()
                caseii(A, B, c, X, Y, max(slo, Y), st, log, tag, found)
                for a, b, s in found:
                    if okS(s) and s not in used and s not in (X, Y) and isprime(s):
                        fac = sorted(T.BASEFAC + [(x, 1) for x in hs] + [(s, 1), (X, a), (Y, b)])
                        Q = 1; S = 1
                        for p, e in fac: Q *= p**e; S *= sig(p, e)
                        if alpha * S == beta * Q + c:
                            hits.append(tuple(fac))
                            log(f"VERIFIED_HIT factorization={fac} Q={Q} sigma(Q)={S} lhs={alpha*S} rhs={beta*Q+c} equal=True")
            Y = nextp(Y)
        X = nextp(X)
def newstats():
    st = T.newstats(); st.update(nodes=0, i_s=0, ii_pairs=0, oneD_tests=0, oneD_tail=0, corner=0, sinf_low=0, OPEN_D0=0, SXmax=0)
    return st
def nodes_list():
    out = []
    def rec(hs, A, B):
        if A >= B: return
        i = len(hs)
        if i == T.NS - 1:
            if 947 * 947 * A >= 946 * 946 * B: out.append(hs)
            return
        if 947 * 947 * A >= 946 * 946 * B: raise RuntimeError('OPEN_DEEP')
        m = T.NS - i; s = nextp(hs[-1] if hs else 942)
        while 947 * 947 * A * (s + 1)**m > 946 * 946 * B * s**m:
            if okS(s): rec(hs + [s], A * (s + 1), B * s)
            s = nextp(s)
    rec([], 104 * T.S0, 105 * T.H0); return out
def control():
    from sympy import mod_inverse
    from math import gcd
    n = 0
    def nx(x, ok=okS):
        x = nextp(x)
        while not ok(x): x = nextp(x)
        return x
    base = [nx(942)]
    while len(base) < T.NS - 1: base.append(nx(base[-1]))
    anyp = lambda x: x not in base
    plans = [(1009, 3, 2179, 2, nx(6000)),        # (ii) Y < s
             (1013, 2, 1499, 5, nx(9000)),        # (ii)
             (1019, 4, nx(20000, anyp), 2, nx(3000)),  # (i) s < Y
             (953, 2, nx(15000, anyp), 3, nx(2600))]   # (i)
    for X, a, Y, b, s6 in plans:
        if not isprime(X): X = nextp(X)
        fac = T.BASEFAC + [(x, 1) for x in base] + [(s6, 1), (X, a), (Y, b)]
        Q = 1; S = 1
        for p, e in fac: Q *= p**e; S *= sig(p, e)
        if gcd(S, Q) != 1: print('skip gcd', fac); continue
        al = mod_inverse(S, Q); be = (al * S - 1) // Q
        H = T.H0; Sg = T.S0
        for x in base: H *= x; Sg *= x + 1
        A, B = al * Sg, be * H
        isopen = 947 * 947 * A >= 946 * 946 * B
        U1 = base[-1]
        while A * U1**3 > B * (U1 - 1)**3: U1 += 1
        st = newstats(); hits = []
        node(base, al, be, 1, st, hits, print)
        ok = tuple(sorted(fac)) in hits
        print(f"open5 control X^a={X}^{a} Y^b={Y}^{b} s6={s6} node_open={isopen} U1={U1-1} case={'ii' if Y < s6 else 'i'} found={ok} {st}", flush=True)
        assert isopen and s6 > U1 - 1 and ok; n += 1
    # 1D lemma regression: random planted
    import random; random.seed(5)
    k = 0
    while k < 2000:
        Y = random.choice([7, 11, 13, 101, 103]); b = random.randint(2, 7); s = random.randint(50, 10**6)
        w = Y**b; P = random.randint(w * s + 1, 10 * w * s + 10**6)
        Qq = P * sig(Y, b) * (s + 1) // (w * s)
        c = P * sig(Y, b) * (s + 1) - Qq * w * s
        if not 0 < c < P: continue
        got = set(); oneD(P, Qq, Y, c, 1, lambda bb, ss: got.add((bb, ss)), newstats())
        assert (b, s) in got, (P, Qq, Y, b, s, c); k += 1
    print("1D lemma: recovered 2000/2000 random planted (b, s)"); n += 1
    print("controls passed:", n); print("CONTROL OK")
def work(hs):
    st = newstats(); hits = []; lines = []; t = time.time()
    node(list(hs), 104, 105, 157, st, hits, lines.append)
    return hs, st, hits, lines, time.time() - t
if __name__ == '__main__':
    if sys.argv[1] == 'nodes': print(len(nodes_list()))
    elif sys.argv[1] == 'control': control()
    elif sys.argv[1] == 'run':
        from multiprocessing import Pool
        OUT = sys.argv[2]; us = [tuple(x) for x in nodes_list()]; done = set()
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): done.add(tuple(int(x) for x in l.split()[1].split(',')))
        todo = [u for u in us if u not in done]
        print(f"nodes={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, todo, chunksize=4):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {','.join(map(str, u))} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
