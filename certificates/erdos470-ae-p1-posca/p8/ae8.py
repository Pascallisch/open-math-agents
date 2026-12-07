"""AE-P8: shifted p^2 plus five singletons with 631 (Posca / Grok Bot / Team Existence).
G = 317^4 * 631, B0 = 104 sigma(G), C0 = 105 G.  M = p^2 s_1...s_5, six distinct fresh primes > 942.
Equation  B0 sigma(M) = C0 M + c,  c = 157 (original E942) or c = -1 (shifted construction, five-index-gap.md).
Forced (both signs): gcd(sigma(M), 105 G) = 1, hence every singleton s = 1 (mod 3) and p = 2 (mod 3)
(sigma(G) = 2, 2^5 = 2, need sigma(M) = 2 resp. B0 sigma(M) = 2: sigma(p^2) = 1).
Sorted tree: six primes ascending, labels = permutations of '211111' (6 patterns); prefix = first four.
  deficiency: A sigma(h^e) < B h^e for the next prime (necessary for both signs: every prefix index < final < X);
  reachability (valid for c >= -1): A prod sigma(h^e') >= (B - 1) prod h^e' over the remaining labels at h.
Terminal {u^a < v^b}: u from the first deficient value while A sigma(u^a) u >= B u^a (u-1) (valid for c >= -1);
  v exact: b = 1: v = (A' - c)/d';  b = 2: v = floor(B'/d'), k = B' mod d' | d' + c, sigma(v) = (d'+c)/k
  (k < d' since c < d'(sigma - 1); d' + c > 0 needed).  Survivors checked in the original equation.
  python3 ae8.py units | control | run C OUT
"""
import sys, os, time
from math import gcd
from itertools import permutations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ae'))
from ae_search import sig, nextp, isprime
GFAC = [(317, 4), (631, 1)]
H0 = 317**4 * 631; S0 = sig(317, 4) * 632
BAD = 3 * 5 * 7 * 317 * 631
PATTERNS = sorted(set(permutations('211111')))
EXP = {'2': 2, '1': 1}; MOD3 = {'2': 2, '1': 1}
def admissible(h, lab): return h % 3 == MOD3[lab] and gcd(sig(h, EXP[lab]), BAD) == 1
def newstats(): return dict(prefixes=0, u=0, idhits=0, GAP=0, Umax=0, vmax=0)
def first_def(A, B, e, h):
    f = lambda x: A * sig(x, e) - B * x**e
    if f(h) < 0: return h
    a, b = h, 2 * h
    while f(b) >= 0: a, b = b, 2 * b
    while b - a > 1:
        m = (a + b) // 2
        if f(m) >= 0: a = m
        else: b = m
    return nextp(a)
def reach(A, B, h, rem):
    L = A; R = B - 1
    for e in rem: L *= sig(h, e); R *= h**e
    return L >= R
def last(Ap, Bp, b, c):
    d = Bp - Ap
    if d <= 0 or d + c <= 0: return None
    if b == 1:
        return (Ap - c) // d if (Ap - c) % d == 0 else None
    v, k = divmod(Bp, d)
    if k == 0 or (d + c) % k: return None
    return v if 1 + v == (d + c) // k else None
def tree(pat, alpha, beta, c, st, hits, log, h1=None, fixed=None):
    exps = [EXP[x] for x in pat]
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if i == 4: st['prefixes'] += 1; terminal(pat, hs, A, B, alpha, beta, c, st, hits, log); return
        lab = pat[i]; e = EXP[lab]
        h = first_def(A, B, e, nextp(hs[-1] if hs else 942))
        while reach(A, B, h, exps[i:]):
            lim = fixed[i] if fixed is not None and i < len(fixed) else (h1 if i == 0 else None)
            if (lim is None or h == lim) and admissible(h, lab): rec(hs + [h], H * h**e, Sg * sig(h, e))
            if lim is not None and h >= lim: return
            h = nextp(h)
    rec([], H0, S0)
def terminal(pat, hs, A, B, alpha, beta, c, st, hits, log):
    la, lb = pat[4], pat[5]; a, b = EXP[la], EXP[lb]; used = set(hs) | {317, 631}
    u = first_def(A, B, a, nextp(hs[-1])); u0 = u
    while A * sig(u, a) * u >= B * u**a * (u - 1):
        if u - u0 > 5 * 10**7: st['GAP'] += 1; log(f"GAP {''.join(pat)} {hs} u>{u}"); return
        st['u'] += 1
        if u not in used and admissible(u, la):
            v = last(A * sig(u, a), B * u**a, b, c)
            if v is not None:
                st['idhits'] += 1; st['vmax'] = max(st['vmax'], v)
                if v > u and v not in used and admissible(v, lb) and isprime(v):
                    fac = sorted(GFAC + [(h, EXP[l]) for h, l in zip(hs, pat)] + [(u, a), (v, b)])
                    Q = 1; S = 1
                    for pp, ee in fac: Q *= pp**ee; S *= sig(pp, ee)
                    L, R = alpha * S, beta * Q + c
                    if L == R:
                        hits.append(tuple(fac)); log(f"VERIFIED_HIT c={c} factorization={fac} Q={Q} sigma(Q)={S} lhs={L} rhs={R} equal=True")
        u = nextp(u)
    st['Umax'] = max(st['Umax'], u)
def units():
    out = []; A, B = 104 * S0, 105 * H0
    for pat in PATTERNS:
        h = first_def(A, B, EXP[pat[0]], 943); exps = [EXP[x] for x in pat]
        while reach(A, B, h, exps):
            if admissible(h, pat[0]): out.append((''.join(pat), h))
            h = nextp(h)
    return out
def control():
    from sympy import mod_inverse
    n = 0
    def nx(x, lab):
        x = nextp(x)
        while not admissible(x, lab): x = nextp(x)
        return x
    for pat in PATTERNS:
        hs = []; x = 950
        for l in pat[:4]: x = nx(x, l); hs.append(x)
        u = nx(hs[-1] * 3, pat[4]); v = nx(u * 2, pat[5])
        fac = GFAC + [(h, EXP[l]) for h, l in zip(hs, pat)] + [(u, EXP[pat[4]]), (v, EXP[pat[5]])]
        Q = 1; S = 1
        for pp, ee in fac: Q *= pp**ee; S *= sig(pp, ee)
        if gcd(S, Q) != 1: print('skip gcd', pat); continue
        for cc in (1, -1):
            al = mod_inverse(S, Q) if cc == 1 else (-mod_inverse(S, Q)) % Q
            be = (al * S - cc) // Q; assert al * S - be * Q == cc
            for head in (4, 2):
                st = newstats(); hits = []
                tree(pat, al, be, cc, st, hits, lambda m: None, fixed=hs[:head])
                ok = tuple(sorted(fac)) in hits
                print(f"control pattern={''.join(pat)} c={cc:+d} planted {hs}+({u}^{EXP[pat[4]]},{v}^{EXP[pat[5]]}) head={head} found={ok} {st}", flush=True)
                assert ok; n += 1
    pat = PATTERNS[0]; st = newstats(); hits = []
    tree(pat, 104, 105, 157, st, hits, lambda m: None, fixed=[953 if pat[0] == '1' else 967])
    assert st['prefixes'] == 0; print(f"negative control: inadmissible first prime for {''.join(pat)} -> 0 prefixes"); n += 1
    print("controls passed:", n); print("CONTROL OK")
def work(arg):
    u, c = arg; st = newstats(); hits = []; lines = []; t = time.time()
    tree(tuple(u[0]), 104 * 1, 105 * 1, c, st, hits, lines.append, h1=u[1])
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'units': print(len(units()))
    elif cmd == 'control': control()
    elif cmd == 'run':
        from multiprocessing import Pool
        c = int(sys.argv[2]); OUT = sys.argv[3]; us = units(); done = set()
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): a = l.split()[1].split(','); done.add((a[0], int(a[1])))
        todo = [u for u in us if u not in done]
        print(f"c={c} units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, [(u, c) for u in todo], chunksize=1):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {u[0]},{u[1]} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
