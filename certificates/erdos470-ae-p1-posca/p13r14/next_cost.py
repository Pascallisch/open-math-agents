"""Count-only cost of remaining P13 shapes Q = H t^a r(r+6), shift +157: rank-14 a=2, and a=4 on both seeds.
Same reduction (t >= y_a, r >= r_lo, two-coordinate cut, local projections mod 8..71, director count_interval)."""
import sys, gap6_split_director as G
from math import prod
def sig(t, a): return sum(t**i for i in range(a+1))
def first_true(p, lo):
    hi = lo+1
    while not p(hi): hi = lo + 2*(hi-lo)
    while lo+1 < hi:
        m = (lo+hi)//2
        if p(m): hi = m
        else: lo = m
    return hi
def last_true(p, lo):
    hi = lo+1
    while p(hi): hi = lo + 2*(hi-lo)
    while lo+1 < hi:
        m = (lo+hi)//2
        if p(m): lo = m
        else: hi = m
    return lo
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
for seed, a in (("rank14", 2), ("trap", 4), ("rank14", 4)):
    name, H, S, _ = [s for s in G.seeds if s[0] == seed][0]
    A, B = 104*S, 105*H; d = B - A
    y = first_true(lambda t: B*t**a > A*sig(t, a), A//d - 5)
    rlo = first_true(lambda r: B*r*(r+6) - A*(r+1)*(r+7) > 0, 2*(A//d) - 10)
    P = {}
    for p, m in PP:
        tc, rc = set(), set()
        for r in range(m):
            if (r*(r+6)) % p == 0: continue
            for t in range(1, m):
                if t % p == 0: continue
                out = sig(t, a)*(r+1)*(r+7)
                if (H*105*157) % p == 0 and out % p == 0: continue
                if (A*out - B*pow(t, a, m)*r*(r+6) - 157) % m == 0: rc.add(r); tc.add(t)
        P[m] = (sorted(rc), sorted(tc))
    empty = [m for m in P if not P[m][0] or not P[m][1]]
    print(f"{seed} a={a}: y={y} r_lo={rlo} empty projections {empty}", flush=True)
    if empty: print("   CLOSED LOCALLY by", empty); continue
    best = None
    for num, den in ((2,1),(9,4),(5,2),(3,1),(4,1),(6,1)):
        c = -(-(num*A)//(den*d)); Pc, Tc = A*(c+1)*(c+7), B*c*(c+6) - A*(c+1)*(c+7)
        if Tc <= 0: continue
        u = last_true(lambda t: Tc*t**a < Pc*(sig(t, a) - t**a), y)
        res = []
        for arm, (lo, hi) in enumerate(((rlo, c-1), (y, u))):
            groups = []
            for p, m in PP:
                if G.safe_add(groups, m, P[m][arm], 1000000): groups.append((m, P[m][arm]))
            n, per, _ = G.count_interval(groups, lo, hi)
            res.append((n, prod(len(P[m][arm])/m for p, m in PP)*(hi-lo+1)))
        est = res[0][0]*31e-9 + res[1][0]*15e-9
        print(f"   k={num}/{den} c={c} u={u}: r cand {res[0][0]} slots~{res[0][1]:.3g}; t cand {res[1][0]} slots~{res[1][1]:.3g}; est {est:.0f} core-s", flush=True)
        if best is None or est < best[0]: best = (est, num, den)
    print("   BEST", best, flush=True)
