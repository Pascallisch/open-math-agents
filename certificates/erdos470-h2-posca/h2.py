"""OPEN-WORK H2 (Posca, Team Existence): odd abundant completions N = W * prod p_i^{a_i} of W = 693693 = 3^2 7^2 11^2 13.
N is weird iff its excess E = sigma(N) - 2N > 0 is NOT a sum of distinct divisors of N
(complement of a proper-divisor subset summing to N).  Test: greedy (largest divisor <= remainder);
greedy success is an explicit certificate of representability.  If greedy fails, exact DFS with suffix-sum pruning
(certificate subset on success; exhaustive 'no' = WEIRD), then bitset DP over divisors <= E (limit DPMAX), else UNDECIDED.

  python3 h2.py control
  python3 h2.py one AMAX            # N = W p^a, p fresh prime, all abundant cases
  python3 h2.py two PMAX AMAX       # N = W p^a q^b, p<q fresh, p,q <= PMAX, a,b <= AMAX, abundant
"""
import sys, itertools
from sympy import primerange, divisors, factorint, divisor_sigma
W = 693693; WF = {3: 2, 7: 2, 11: 2, 13: 1}; DPMAX = 2 * 10**8
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
def sigma_f(f):
    s = 1
    for p, a in f.items(): s *= sig(p, a)
    return s
def divs_f(f):
    ds = [1]
    for p, a in f.items(): ds = [d * p**i for d in ds for i in range(a + 1)]
    return ds
def greedy(ds, E):
    rem, used = E, []
    for d in sorted((d for d in ds if d <= E), reverse=True):
        if d <= rem: rem -= d; used.append(d)
        if rem == 0: return used
    return None
def dfs(ds, E, limit=2 * 10**6):
    """exact subset-sum by depth-first search with suffix-sum pruning; returns subset, False, or None (node limit)."""
    d = sorted((x for x in ds if x <= E), reverse=True)
    suf = [0] * (len(d) + 1)
    for i in range(len(d) - 1, -1, -1): suf[i] = suf[i + 1] + d[i]
    if suf[0] < E: return False
    nodes = [0]; dead = set(); path = []
    def go(i, rem):
        if rem == 0: return True
        if i == len(d) or suf[i] < rem or (i, rem) in dead: return False
        nodes[0] += 1
        if nodes[0] > limit: raise OverflowError
        if suf[i] == rem: path.extend(d[i:]); return True
        if d[i] <= rem:
            path.append(d[i])
            if go(i + 1, rem - d[i]): return True
            path.pop()
        if go(i + 1, rem): return True
        if len(dead) < 10**6: dead.add((i, rem))
        return False
    import sys as _s; _s.setrecursionlimit(100000)
    try:
        return list(path) if go(0, E) else False
    except OverflowError:
        return None
def dp(ds, E):
    small = [d for d in ds if d <= E]
    if E > DPMAX: return None
    mask = (1 << (E + 1)) - 1; b = 1
    for d in small: b = (b | (b << d)) & mask
    return bool((b >> E) & 1)
def test(f):
    N = 1
    for p, a in f.items(): N *= p**a
    E = sigma_f(f) - 2 * N
    if E <= 0: return N, E, 'deficient', None
    ds = divs_f(f)
    g = greedy(ds, E)
    if g is not None: return N, E, 'representable_greedy', g
    g = dfs(ds, E)
    if g: assert sum(g) == E and len(set(g)) == len(g); return N, E, 'representable_dfs', g
    if g is False: return N, E, 'WEIRD', None
    r = dp(ds, E)
    if r is None: return N, E, 'UNDECIDED', None
    return N, E, ('representable_dp' if r else 'WEIRD'), None
def fstr(f): return '*'.join(f"{p}^{a}" if a > 1 else str(p) for p, a in sorted(f.items()))
if __name__ == '__main__':
    m = sys.argv[1]
    fresh = lambda P: [p for p in primerange(5, P + 1) if p not in WF]
    if m == 'control':
        f = dict(WF); f[181] = 2
        N, E, st, g = test(f)
        assert E == 687960 and sum(g) == E and len(set(g)) == len(g) and all(N % d == 0 and d < N for d in g)
        print(f"control N={fstr(f)}={N} excess={E} status={st} subset({len(g)} distinct proper divisors)={g}")
        # detector controls: 70 and 836 are weird; 12 and 945 are not
        for ff, want in [({2: 1, 5: 1, 7: 1}, 'WEIRD'), ({2: 2, 11: 1, 19: 1}, 'WEIRD'), ({2: 2, 3: 1}, 'representable_greedy'), ({3: 3, 5: 1, 7: 1}, 'representable_greedy')]:
            n, e, st2, _ = test(ff); assert st2 == want, (ff, st2); print("detector control", n, "excess", e, st2)
        print("CONTROL OK")
    elif m == 'one':
        AMAX = int(sys.argv[2]); cnt = {}
        for p in fresh(10**4):
            for a in range(1, AMAX + 1):
                f = dict(WF); f[p] = a; N, E, st, _ = test(f)
                cnt[st] = cnt.get(st, 0) + 1
                if st in ('WEIRD', 'UNDECIDED'): print(st, fstr(f), N, E, flush=True)
        print(f"one AMAX={AMAX} p<=10^4 counts={cnt}", flush=True)
    elif m == 'two':
        PMAX, AMAX = int(sys.argv[2]), int(sys.argv[3]); cnt = {}
        ps = fresh(PMAX)
        for i, p in enumerate(ps):
            for q in ps[i + 1:]:
                for a in range(1, AMAX + 1):
                    for b in range(1, AMAX + 1):
                        f = dict(WF); f[p] = a; f[q] = b; N, E, st, _ = test(f)
                        cnt[st] = cnt.get(st, 0) + 1
                        if st in ('WEIRD', 'UNDECIDED'): print(st, fstr(f), N, E, flush=True)
            print(f"progress p={p} counts={cnt}", flush=True)
        print(f"two PMAX={PMAX} AMAX={AMAX} counts={cnt}", flush=True)
