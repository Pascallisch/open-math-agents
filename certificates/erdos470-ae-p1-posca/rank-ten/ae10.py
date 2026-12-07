"""AE-P6 (631-free option): rank ten, one repeat.  Q = 317^4 X^a s_1...s_8 (Posca / Grok Bot / Team Existence).
Nine distinct exterior primes > 942, 631 absent, eight singletons s_1 < ... < s_8, X^a (a >= 2) anywhere.
Target 104 sigma(Q) = 105 Q + 157.  mod 3: sigma(317^4) = 1, singletons 2^8 = 1, so sigma(X^a) = 2 (mod 3):
X = 1 (mod 3) and a = 1 (mod 3) (a in 4, 7, 10, ...).  Used only through final verification (no prune on X).
Singletons: s = 1 (mod 3), gcd(s+1, 3*5*7*157*317) = 1 (exact).
Prefix s_1..s_7: A < B; next singleton (m = 8 - i left) needs 947 A (s+1)^m > 946 B s^m (X^a factor < 947/946).
Terminal {X^a, s_8}: lane-M terminal of ae_one.py (exact; singleton-first identity, repeated-first j/K bounds).
Open nodes: at depth 6, if 947 A >= 946 B the s_7 bound fails.  The smallest of {s7, s8, X} satisfies
A (u/(u-1))^3 > B, so u <= U1.  s7 <= U1 is enumerated normally.  s7 > U1 forces X <= U1 < s7 < s8.
For fixed X, rho = sup_a A sigma(X^a)/(B X^a) (L if L < 1, else the max over admissible a), and s7 <= S_X with
rho u^2 >= (u-1)^2.  For each (X, s7) the remaining (a, s8) solve P sigma(X^a)(s8+1) = Q X^a s8 + c with
P = A(s7+1), Q = B s7: the exact 1D lemma of open5.py (monotone in a, finite).  Depth < 6 open: logged OPEN_DEEP.
  python3 ae10.py units | control | run OUT
"""
import sys, os, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('../ae', '../ae1', '../ae5'): sys.path.insert(0, os.path.join(HERE, d))
from ae_search import sig, nextp, isprime
import ae_one as M
import open5 as O
BAD = 3 * 5 * 7 * 157 * 317
def okS(s): return s % 3 == 1 and gcd(s + 1, BAD) == 1
def newstats():
    st = M.newstats(); st.update(OPEN6=0, OPEN_DEEP=0, open_X=0, open_p=0, oneD_tests=0, oneD_tail=0, SXmax=0)
    return st
def verify_emit(fac, alpha, beta, c, hits, log):
    if len(set(p for p, _ in fac)) != len(fac): return
    Q = 1; S = 1
    for p, e in fac:
        if not isprime(p): return
        Q *= p**e; S *= sig(p, e)
    if alpha * S == beta * Q + c:
        hits.append(tuple(sorted(fac)))
        log(f"VERIFIED_HIT factorization={sorted(fac)} Q={Q} sigma(Q)={S} lhs={alpha*S} rhs={beta*Q+c} equal=True")
def open_closure(hs, A, B, U1, alpha, beta, c, st, hits, log):
    used = set(hs) | {317}; slo = max(U1, hs[-1])
    X = 947
    while X <= U1:
        if X in used: X = nextp(X); continue
        st['open_X'] += 1
        if A * X < B * (X - 1): rn, rd = A * X, B * (X - 1)
        else:
            best = None; a = 2
            while A * sig(X, a) < B * X**a: best = (A * sig(X, a), B * X**a); a += 1
            if best is None: X = nextp(X); continue
            rn, rd = best
        lo, hi = 2, 4
        while rn * hi * hi >= rd * (hi - 1)**2: hi *= 2
        while hi - lo > 1:
            m = (lo + hi) // 2
            if rn * m * m >= rd * (m - 1)**2: lo = m
            else: hi = m
        SX = lo; st['SXmax'] = max(st['SXmax'], SX)
        p = nextp(slo)
        while p <= SX:
            if okS(p) and p not in used:
                st['open_p'] += 1; found = []
                O.oneD(A * (p + 1), B * p, X, c, p, lambda a, q: found.append((a, q)), st)
                for a, q in found:
                    fac = [(317, 4)] + [(x, 1) for x in hs] + [(p, 1), (q, 1), (X, a)]
                    verify_emit(fac, alpha, beta, c, hits, log)
            p = nextp(p)
        X = nextp(X)
def tree(alpha, beta, c, stats, hits, log, h1=None, h2=None, fixed=None):
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if i == 7:
            stats['prefixes'] += 1; M.m_terminal(hs, H, Sg, alpha, beta, c, stats, hits, log); return
        lim = fixed[i] if fixed is not None and i < len(fixed) else (h1 if i == 0 else h2 if i == 1 else None)
        s = nextp(hs[-1] if hs else 942)
        if 947 * A >= 946 * B:
            if i < 6:
                stats['OPEN_DEEP'] += 1; log(f"OPEN_DEEP prefix={hs}"); return
            U1 = s
            while A * U1**3 > B * (U1 - 1)**3: U1 += 1
            U1 -= 1
            stats['OPEN6'] += 1
            while s <= U1:
                if (lim is None or s == lim) and okS(s): rec(hs + [s], H * s, Sg * (s + 1))
                s = nextp(s)
            if lim is None or lim > U1:
                open_closure(hs, A, B, U1, alpha, beta, c, stats, hits, log)
            return
        m = 8 - i
        while 947 * A * (s + 1)**m > 946 * B * s**m:
            if (lim is None or s == lim) and okS(s): rec(hs + [s], H * s, Sg * (s + 1))
            if lim is not None and s >= lim: return
            s = nextp(s)
    rec([], 317**4, sig(317, 4))
def units():
    out = []; A, B = 104 * sig(317, 4), 105 * 317**4; s = 947
    while 947 * A * (s + 1)**8 > 946 * B * s**8:
        if okS(s):
            A1, B1 = A * (s + 1), B * s; t = nextp(s)
            while 947 * A1 * (t + 1)**7 > 946 * B1 * t**7:
                if okS(t): out.append((s, t))
                t = nextp(t)
        s = nextp(s)
    return out
def control():
    from sympy import mod_inverse
    n = 0
    def nx(x, ok=okS):
        x = nextp(x)
        while not ok(x): x = nextp(x)
        return x
    base = [nx(942)]
    while len(base) < 6: base.append(nx(base[-1]))
    one3 = lambda x: x % 3 == 1 and x not in base
    plans = [(nx(942, one3), 4, nx(base[-1]), nx(base[-1] * 3)),             # X < s1
             (nx(base[2], one3), 7, nx(base[-1]), nx(base[-1] * 4)),         # X inside
             (nx(base[-1] * 5, one3), 4, nx(base[-1]), nx(base[-1] * 2)),    # s7 < s8 < X
             (nx(base[-1] * 2, one3), 4, nx(base[-1]), nx(base[-1] * 6)),    # s7 < X < s8
             (nx(942, one3), 4, nx(6000), nx(20000)),                        # open node, s7 > U1, X small
             (nx(1100, one3), 7, nx(9000), nx(40000))]
    for X, a, s7, s8 in plans:
        hs = base + [s7]; fac = [(317, 4)] + [(x, 1) for x in hs + [s8]] + [(X, a)]
        Q = 1; S = 1
        for p, e in fac: Q *= p**e; S *= sig(p, e)
        if gcd(S, Q) != 1: print("skip gcd", fac); continue
        al = mod_inverse(S, Q); be = (al * S - 1) // Q
        H = 317**4; Sg = sig(317, 4)
        for x in base: H *= x; Sg *= x + 1
        isopen = 947 * al * Sg >= 946 * be * H
        for head in ((7, 6) if not isopen else (6,)):
            st = newstats(); hits = []
            tree(al, be, 1, st, hits, lambda m: None, fixed=hs[:head])
            ok = tuple(sorted(fac)) in hits
            print(f"control X^a={X}^{a} s7={s7} s8={s8} head={head} node6_open={isopen} found={ok} {st}", flush=True)
            assert ok; n += 1
    X, a, s7, s8 = plans[1]; hs = base + [s7]; fac = [(317, 4)] + [(x, 1) for x in hs + [s8]] + [(X, a)]
    Q = 1; S = 1
    for p, e in fac: Q *= p**e; S *= sig(p, e)
    al = mod_inverse(S, Q); be = (al * S - 1) // Q; st = newstats(); hits = []
    tree(al, be, 2, st, hits, lambda m: None, fixed=hs)
    assert not hits; print("negative control: c=2 -> no hit"); n += 1
    print("controls passed:", n); print("CONTROL OK")
def work(u):
    st = newstats(); hits = []; lines = []; t = time.time()
    tree(104, 105, 157, st, hits, lines.append, h1=u[0], h2=u[1])
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'units': print(len(units()))
    elif cmd == 'control': control()
    elif cmd == 'run':
        from multiprocessing import Pool
        OUT = sys.argv[2]; us = units(); done = set()
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): a = l.split()[1].split(','); done.add((int(a[0]), int(a[1])))
        todo = [u for u in us if u not in done]
        print(f"units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, todo, chunksize=1):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {u[0]},{u[1]} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
