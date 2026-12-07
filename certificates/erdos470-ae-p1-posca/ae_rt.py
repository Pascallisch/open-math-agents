"""AE-P1 family RT (Posca, Team Existence, E470-P1):
    Q = 317^4 * r^2 * t^4 * s_1 ... s_6,  eight distinct fresh primes > 942, 631 absent,  104 sigma(Q) = 105 Q + 157.

Forced congruences (mod 3).  105Q + 157 = 1 and 104 = 2 (mod 3), so sigma(Q) = 2.  sigma(317^4) = 1 (317 = 2).
A singleton s = 2 gives 3 | s+1, so every s = 1 (s+1 = 2).  r = 1 gives 3 | sigma(r^2), so r = 2 (sigma = 1).
Then 1 * 1 * sigma(t^4) * 2^6 = 2 forces sigma(t^4) = 2, i.e. t = 1 (t = 2 gives sigma = 1).  So the card's
congruences are necessary; the search uses them only as an exact prune.

Scope of this exhaustive run: the two largest of the eight primes are singletons p < q (two-singleton terminal);
r and t are anywhere among the six smaller primes.  Prefix H = 317^4 * (six primes in increasing order, labelled by a
pattern with one 'r' (exponent 2) and one 't' (exponent 4) and four singletons) -> 30 patterns.
Bounds (exact integers, alpha = 104, beta = 105):
  * deficiency: the next prime h with exponent e needs alpha S sigma(h^e) < beta H h^e; the set of such h is
    {h > root} (one sign change), found by bisection;
  * reachability: alpha S prod_{remaining e'} sigma(h^e') > beta H prod h^e' (all remaining primes >= h);
  * terminal: ae_search.complete (route W window / route F PARI factoring of AB - 157 d), exact verification.
Unit = (pattern, h1).  Every unit is exhaustive.

  python3 ae_rt.py units | control | run OUT
"""
import sys, os, time
from itertools import permutations
import ae_search as S
from ae_search import sig, nextp, isprime
PATTERNS = sorted(set(permutations('rt1111')))
EXP = {'r': 2, 't': 4, '1': 1}; MOD3 = {'r': 2, 't': 1, '1': 1}
def first_def(alpha, beta, H, Sg, e, h):
    f = lambda x: alpha * Sg * sig(x, e) - beta * H * x**e      # need f < 0
    if f(h) < 0: return h
    a, b = h, 2 * h
    while f(b) >= 0: a, b = b, 2 * b
    while b - a > 1:
        m = (a + b) // 2
        if f(m) >= 0: a = m
        else: b = m
    return nextp(a)
def reach(alpha, beta, H, Sg, h, rem):
    A, B = alpha * Sg, beta * H
    for e in rem: A *= sig(h, e); B *= h**e
    return A > B
def tree(pat, alpha, beta, c, stats, hits, log, fixed=None, h1_only=None):
    """exhaustive tree for one pattern; fixed = list of leading primes (controls), h1_only = restrict first prime."""
    exps = [EXP[x] for x in pat] + [1, 1]
    H0, S0 = 317**4, sig(317, 4)
    def rec(hs, H, Sg):
        i = len(hs)
        if alpha * Sg >= beta * H: return
        if i == 6:
            stats['prefixes'] += 1
            S.complete(H, Sg, hs, alpha, beta, c, stats, hits, log, [(317, 4)]); return
        lab = pat[i]; e = EXP[lab]; rem = exps[i:]
        last = hs[-1] if hs else 942
        h = first_def(alpha, beta, H, Sg, e, nextp(last))
        if fixed and i < len(fixed):
            h = fixed[i]
            if h % 3 == MOD3[lab] and alpha * Sg * sig(h, e) < beta * H * h**e and reach(alpha, beta, H, Sg, h, rem):
                rec(hs + [h], H * h**e, Sg * sig(h, e))
            return
        while reach(alpha, beta, H, Sg, h, rem):
            if i == 0 and h1_only is not None and h != h1_only:
                if h > h1_only: return
            elif h % 3 == MOD3[lab] and h != 631:
                rec(hs + [h], H * h**e, Sg * sig(h, e))
            h = nextp(h)
    rec([], H0, S0)
def units(alpha=104, beta=105):
    out = []
    for pat in PATTERNS:
        e = EXP[pat[0]]; exps = [EXP[x] for x in pat] + [1, 1]
        H0, S0 = 317**4, sig(317, 4)
        h = first_def(alpha, beta, H0, S0, e, 943)
        while reach(alpha, beta, H0, S0, h, exps):
            if h % 3 == MOD3[pat[0]]: out.append((''.join(pat), h))
            h = nextp(h)
    return out
def verify(pat, hs):
    fac = [(317, 4)] + [(h, EXP[l]) for h, l in zip(hs[:6], pat)] + [(hs[6], 1), (hs[7], 1)]
    return fac, S.verify(fac)
def newstats(): return {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}
def control():
    from sympy import mod_inverse
    from math import gcd
    n = 0
    cases = [('r1t111', [953, 967, 1021, 1033, 1051, 1063]), ('1111rt', [967, 997, 1009, 1033, 1049, 1093]),
             ('t1r111', [1021, 1051, 1097, 1123, 1153, 1171]), ('11t1r1', [967, 1009, 1069, 1087, 1103, 1117])]
    for pat, hs in cases:
        assert all(h % 3 == MOD3[l] for h, l in zip(hs, pat))
        H, Sg = 317**4, sig(317, 4)
        for h, l in zip(hs, pat): H *= h**EXP[l]; Sg *= sig(h, EXP[l])
        p = next(x for x in iter(lambda c=[hs[-1] * 7]: (c.__setitem__(0, nextp(c[0])) or c[0]), None) if x % 3 == 1)
        q = next(x for x in iter(lambda c=[p * 3]: (c.__setitem__(0, nextp(c[0])) or c[0]), None) if x % 3 == 1)
        Q, SQ = H * p * q, Sg * (p + 1) * (q + 1)
        if gcd(SQ, Q) != 1: continue
        al = mod_inverse(SQ, Q); be = (al * SQ - 1) // Q
        for head in (4, 3):
            st = newstats(); hits = []
            tree(tuple(pat), al, be, 1, st, hits, lambda m: None, fixed=hs[:head])
            ok = tuple(hs) + (p, q) in hits
            print(f"tree control pattern={pat} head={hs[:head]} planted +({p},{q}) found={ok} {st}", flush=True); assert ok; n += 1
        if 105 * H > 104 * Sg:
            c0 = 104 * SQ - 105 * Q; S.WMAX = 0; st = newstats(); hits = []
            S.complete(H, Sg, hs, 104, 105, c0, st, hits, lambda m: None, [(317, 4)]); S.WMAX = 2 * 10**6
            ok = tuple(hs) + (p, q) in hits
            print(f"route-F control pattern={pat} {hs}+({p},{q}) c0={c0} found={ok} {st}", flush=True); assert ok; n += 1
    # negative control: a congruence-violating label is never entered (r = 1 mod 3 prefix is rejected)
    st = newstats(); hits = []
    tree(('r', '1', 't', '1', '1', '1'), 104, 105, 157, st, hits, lambda m: None, fixed=[967])  # 967 = 1 mod 3
    assert st['prefixes'] == 0; print("negative control: r = 967 (= 1 mod 3) prunes the whole subtree")
    print("controls passed:", n); print("CONTROL OK")
def work(u):
    pat, h1 = u; st = newstats(); hits = []; lines = []; t = time.time()
    tree(tuple(pat), 104, 105, 157, st, hits, lines.append, h1_only=h1)
    for hp in hits:
        fac, (Q, SQ, lhs, rhs, ok) = verify(pat, list(hp))
        lines.append(f"VERIFIED_HIT pattern={pat} factorization={fac} Q={Q} sigma(Q)={SQ} 104sigma={lhs} 105Q+157={rhs} equal={ok}")
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    if sys.argv[1] == 'units':
        us = units(); print(len(us)); from collections import Counter; print(Counter(p for p, h in us))
    elif sys.argv[1] == 'control': control()
    elif sys.argv[1] == 'run':
        from multiprocessing import Pool
        OUT = sys.argv[2]; us = units(); done = set()
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): a = l.split()[1].split(','); done.add((a[0], int(a[1])))
        todo = [u for u in us if u not in done]
        print(f"units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, todo):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {u[0]},{u[1]} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
