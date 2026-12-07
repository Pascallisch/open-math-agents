"""AE-P1 nine-exterior-singleton lane (Posca / Grok Bot / Team Existence, E470-P1).
Q = 317^4 * s_1 ... s_9, nine distinct primes 942 < s_1 < ... < s_9, 631 absent; 104 sigma(Q) = 105 Q + 157.
mod 3: sigma(317^4) = 1, each s = 1 forced (s = 2 gives 3 | s+1), 2^9 = 2: consistent (no obstruction).
Exact prune: gcd(s+1, 3*5*7*157*317) = 1 for every singleton (gcd(sigma(Q),105) | 157, gcd(sigma(Q),Q) | 157).
Prefix = s_1..s_7 in increasing order: deficiency A < B at every node and reachability A (s+1)^m > B s^m,
m = 9 - i singletons left, all >= s.  Terminal = exact two-singleton (dp - A)(dq - A) = AB - c d via
ae_search.complete (route W: every prime in the exact p window if <= 2e6 integers; route F: PARI factorisation of
M with 120 s cap -> GAP line; M = 0 -> ZERO_RESULTANT line).  Units = (s_1, s_2), 223 units, each exhaustive.
  python3 ae9.py units | control | run OUT
"""
import sys, os, time
from math import gcd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ae'))
import ae_search as S
from ae_search import sig, nextp
BAD = 3 * 5 * 7 * 157 * 317
def okS(s): return s % 3 == 1 and gcd(s + 1, BAD) == 1 and s != 631
def newstats(): return {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}
def tree(alpha, beta, c, stats, hits, log, h1=None, h2=None, fixed=None):
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if i == 7:
            stats['prefixes'] += 1; S.complete(H, Sg, hs, alpha, beta, c, stats, hits, log, [(317, 4)]); return
        m = 9 - i; s = nextp(hs[-1] if hs else 942)
        lim = fixed[i] if fixed is not None and i < len(fixed) else (h1 if i == 0 else h2 if i == 1 else None)
        while A * (s + 1)**m > B * s**m:
            if (lim is None or s == lim) and okS(s): rec(hs + [s], H * s, Sg * (s + 1))
            if lim is not None and s >= lim: return
            s = nextp(s)
    rec([], 317**4, sig(317, 4))
def units():
    out = []; A, B = 104 * sig(317, 4), 105 * 317**4; s = 947
    while A * (s + 1)**9 > B * s**9:
        if okS(s):
            A1, B1 = A * (s + 1), B * s; t = nextp(s)
            while A1 * (t + 1)**8 > B1 * t**8:
                if okS(t): out.append((s, t))
                t = nextp(t)
        s = nextp(s)
    return out
def control():
    from sympy import mod_inverse
    n = 0
    def nx(x):
        x = nextp(x)
        while not okS(x): x = nextp(x)
        return x
    for start, mp, mq in ((942, 3, 3), (990, 2, 5), (1100, 4, 2)):
        hs = [nx(start)]
        while len(hs) < 7: hs.append(nx(hs[-1]))
        p = nx(hs[-1] * mp); q = nx(p * mq)
        H, Sg = 317**4, sig(317, 4)
        for h in hs: H *= h; Sg *= h + 1
        Q, SQ = H * p * q, Sg * (p + 1) * (q + 1)
        if gcd(SQ, Q) != 1: continue
        al = mod_inverse(SQ, Q); be = (al * SQ - 1) // Q
        for head in (7, 5):
            st = newstats(); hits = []
            tree(al, be, 1, st, hits, lambda m: None, fixed=hs[:head])
            ok = tuple(hs) + (p, q) in hits
            print(f"tree control {hs[:head]} planted ({p},{q}) found={ok} {st}", flush=True); assert ok; n += 1
        if 105 * H > 104 * Sg:
            c0 = 104 * SQ - 105 * Q; S.WMAX = 0; st = newstats(); hits = []
            S.complete(H, Sg, hs, 104, 105, c0, st, hits, lambda m: None, [(317, 4)]); S.WMAX = 2 * 10**6
            ok = tuple(hs) + (p, q) in hits
            print(f"route-F control {hs}+({p},{q}) found={ok} {st}", flush=True); assert ok; n += 1
    st = newstats(); tree(104, 105, 157, st, [], lambda m: None, fixed=[953])     # 953 = 2 mod 3
    assert st['prefixes'] == 0; print("negative control: s1 = 953 (= 2 mod 3) -> 0 prefixes"); n += 1
    print("controls passed:", n); print("CONTROL OK")
def work(u):
    st = newstats(); hits = []; lines = []; t = time.time()
    tree(104, 105, 157, st, hits, lines.append, h1=u[0], h2=u[1])
    for hp in hits:
        fac = [(317, 4)] + [(x, 1) for x in hp]
        Q, SQ, L, R, ok = S.verify(fac)
        lines.append(f"VERIFIED_HIT factorization={fac} Q={Q} sigma(Q)={SQ} 104sigma={L} 105Q+157={R} equal={ok}")
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    if sys.argv[1] == 'units': print(len(units()))
    elif sys.argv[1] == 'control': control()
    elif sys.argv[1] == 'run':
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
