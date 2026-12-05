"""H2: all minimal abundant completions N = W * prod_{fresh} p^e of W = 693693 = 3^2 7^2 11^2 13 by k = 2 or 3
fresh primes, tested exactly for weirdness (Posca, Team Existence).

Minimal: N abundant and N/p deficient for every fresh p | N.  Any abundant fresh-prime completion is a multiple of
a minimal one with at most as many fresh primes; multiples of semiperfect numbers are semiperfect, so if every
minimal completion with <= k fresh primes is semiperfect, no completion with <= k fresh primes is weird.
k=1 (h2.py one): minimal = W*p (fresh p <= 179) and W*181^2; all semiperfect. Hence every fresh prime here is >= 181
and 181 appears at most to the first power (W*p, W*181^2 divide nothing minimal otherwise).

Exact integer arithmetic. Ordering p1 < p2 < ... (fresh, >= 181).  For the last prime r with exponent c (minimal c
making N abundant), the admissible r lie in a window:  r*D < X  (abundance possible, D = deficiency of the prefix
part, X = 2*prefix), and r > (bound from N/p_i deficient), computed from the deficiency of the prefix with one unit
of p_i removed (if that is abundant, the prefix is skipped: no minimal N extends it).  Every r in the window is
checked exactly.  Exponents of non-last primes <= AMAX (coverage limit, reported); r-window capped at RCAP (TRUNCATED).

  python3 h2_min.py k AMAX RCAP [P_LO P_HI]
"""
import sys
from sympy import nextprime, primerange
from h2 import W, WF, sig, sigma_f, test, fstr
SW = sigma_f(WF)
def abundant(f):
    S, X = SW, 2 * W
    for p, e in f: S *= sig(p, e); X *= p**e
    return S > X
def minimal(f):
    if not abundant(f): return False
    for i, (p, e) in enumerate(f):
        g = list(f); g[i] = (p, e - 1)
        if abundant([x for x in g if x[1] > 0]): return False
    return True
def SX(f):
    S, X = SW, 2 * W
    for p, e in f: S *= sig(p, e); X *= p**e
    return S, X
cnt = {}; trunc = [0]
def bump(k): cnt[k] = cnt.get(k, 0) + 1
def last_stage(pre, AMAX, RCAP):
    S, X = SX(pre)
    if S >= X: return
    D = X - S
    rmax = (X - 1) // D                     # need S*(r^(c+1)-1)/(r-1) > X r^c for some c; c->inf: S r > X (r-1)
    lo = pre[-1][0] + 1
    for i, (p, e) in enumerate(pre):       # N/p_i deficient for c=1 at least: S_i*(r+1) <= X_i*r
        g = [x for x in (pre[:i] + [(p, e - 1)] + pre[i + 1:]) if x[1] > 0]
        Si, Xi = SX(g)
        if Si >= Xi: return                 # removing p_i leaves an abundant number for every r: not minimal
        lo = max(lo, Si // (Xi - Si))       # S_i (r+1) <= X_i r  <=>  r >= S_i/(X_i-S_i); (c>1 only raises sigma)
    top = min(rmax, RCAP)
    if rmax > RCAP:
        trunc[0] += 1; print(f"TRUNCATED prefix={pre} r in ({RCAP},{rmax}]", flush=True)
    for r in primerange(max(lo, 182), top + 1):
        if r in WF: continue
        c = 1
        while c <= 64 and not abundant(pre + [(r, c)]): c += 1
        if c > 64: bump('c>64'); continue
        f = pre + [(r, c)]
        if not minimal(f): bump('nonminimal'); continue
        d = dict(WF); d.update(f)
        N, E, st, _ = test(d); bump(st)
        if st in ('WEIRD', 'UNDECIDED'): print(st, fstr(d), N, E, flush=True)
def rec(pre, k, AMAX, RCAP):
    if len(pre) == k - 1: return last_stage(pre, AMAX, RCAP)
    rem = k - len(pre)
    q = nextprime(pre[-1][0] if pre else 180)
    while True:
        if q in WF: q = nextprime(q); continue
        # need prefix * (q/(q-1))^rem abundant-capable: S * q^rem > X * (q-1)^rem
        S, X = SX(pre)
        if S * q**rem <= X * (q - 1)**rem: break
        for e in range(1, (1 if q == 181 else AMAX) + 1):
            g = pre + [(q, e)]
            if abundant(g): break           # prefix already abundant: no minimal extension
            rec(g, k, AMAX, RCAP)
        q = nextprime(q)
if __name__ == '__main__':
    k, AMAX, RCAP = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    if len(sys.argv) > 5:
        plo, phi = int(sys.argv[4]), int(sys.argv[5])
        for p in primerange(max(plo, 181), phi + 1):
            if p in WF: continue
            for e in range(1, (1 if p == 181 else AMAX) + 1):
                g = [(p, e)]
                if abundant(g): break
                if k == 2: last_stage(g, AMAX, RCAP)
                else: rec(g, k, AMAX, RCAP)
            print(f"progress p={p} counts={cnt} truncated={trunc[0]}", flush=True)
    else:
        rec([], k, AMAX, RCAP)
    print(f"DONE k={k} AMAX={AMAX} RCAP={RCAP} {sys.argv[4:]} counts={cnt} truncated={trunc[0]}", flush=True)
