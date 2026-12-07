"""Cost estimate for the next P13 item: Q = H14 t^3 r(r+6) on the rank-14 seed (director's seeds[1]), shift +157.
Same reduction as p13reduce.py (a=3) with the seed swapped; counts only (no arm tests)."""
import gap6_split_director as G
from math import prod
name, H, S, _ = G.seeds[1]
A, B = 104*S, 105*H; d = B - A
sig3 = lambda t: (t+1)*(t*t+1)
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
y = first_true(lambda t: B*t**3 > A*sig3(t), A//d - 5)
rlo = first_true(lambda r: B*r*(r+6) - A*(r+1)*(r+7) > 0, 2*(A//d) - 10)
def proj(p, m):
    tc, rc = set(), set()
    for r in range(m):
        if (r*(r+6)) % p == 0: continue
        for t in range(1, m):
            if t % p == 0: continue
            out = sig3(t)*(r+1)*(r+7)
            if (H*105*157) % p == 0 and out % p == 0: continue
            if (A*out - B*pow(t, 3, m)*r*(r+6) - 157) % m == 0: rc.add(r); tc.add(t)
    return sorted(rc), sorted(tc)
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
P = {m: proj(p, m) for p, m in PP}
print(f"rank14: d>0 {d>0}; A/d={A//d}; y3={y}; r_lo={rlo}; empty projections {[m for m in P if not P[m][0] or not P[m][1]]}")
def u_of(c):
    Pc, Tc = A*(c+1)*(c+7), B*c*(c+6) - A*(c+1)*(c+7)
    return last_true(lambda t: Tc*t**3 < Pc*(t*t+t+1), y)
# trap calibration (measured): r 3.90e9 cand ~ 120 s, t 2.25e10 cand ~ 410 s  -> ns/candidate filled in after sweep
best = None
for num, den in ((2,1),(21,10),(43,20),(11,5),(9,4),(5,2),(3,1)):
    c = -(-(num*A)//(den*d)); u = u_of(c); res = []
    for arm, (lo, hi) in enumerate(((rlo, c-1), (y, u))):
        groups = []
        for p, m in PP:
            if G.safe_add(groups, m, P[m][arm], 1000000): groups.append((m, P[m][arm]))
        n, per, _ = G.count_interval(groups, lo, hi)
        dens = prod(len(P[m][arm])/m for p, m in PP)
        res.append((lo, hi, n, dens*(hi-lo+1)))
    print(f"k={num}/{den} c={c} u={u}: r [{res[0][0]},{res[0][1]}] cand {res[0][2]} slots~{res[0][3]:.3g}; t [{res[1][0]},{res[1][1]}] cand {res[1][2]} slots~{res[1][3]:.3g}")
    tot = res[0][2] + res[1][2]
    if best is None or tot < best[0]: best = (tot, num, den, c, u, res[0][2], res[1][2])
print("BEST", best)
