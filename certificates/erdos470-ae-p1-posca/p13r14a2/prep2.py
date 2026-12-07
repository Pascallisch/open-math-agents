"""AE-P13 rank-14 seed, height a=2: reduction (bounds, local projections, cut k=4) and C tables for p13arm2.
Projections use the director's gap6_split_director.projection (the exact a=2 equation, physical exclusions).
usage: prep2.py            (prints reduction, writes tab_r.txt, tab_t.txt)"""
import gap6_split_director as G
from math import prod
from p13arms2 import Eq2
name, H, S, _ = G.seeds[1]; assert name == 'rank14'
A, B = 104*S, 105*H; d = B - A
E = Eq2(A, B, 157, (4, 1)); y, rlo, c, u = int(E.y), int(E.rlo), int(E.c), int(E.u)
assert B*y*y > A*(y*y+y+1) and not B*(y-1)**2 > A*((y-1)**2+y)
assert B*rlo*(rlo+6) > A*(rlo+1)*(rlo+7) and not B*(rlo-1)*(rlo+5) > A*rlo*(rlo+6)
Pc, Tc = A*(c+1)*(c+7), B*c*(c+6) - A*(c+1)*(c+7)
assert Tc*u*u < Pc*(u+1) and not Tc*(u+1)**2 < Pc*(u+2) and u == G.last_positive(Pc, Tc)
print(f"rank14 a=2: A/d={A//d} y={y} r_lo={rlo} cut k=4 c={c} u={u}")
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
proj = {m: G.projection(A, B, H, p, m) for p, m in PP}
for m in proj: print(f"   projection mod {m}: r {len(proj[m][0])}" + (f" {proj[m][0]}" if m <= 9 else "") + f", t {len(proj[m][1])}" + (f" {proj[m][1]}" if m <= 9 else ""))
assert all(proj[m][0] and proj[m][1] for m in proj)
def halves(groups):
    hs = [[], []]; sizes = [1, 1]
    for q, cl in sorted(groups, key=lambda row: len(row[1]), reverse=True):
        side = sizes.index(min(sizes)); hs[side].append((q, cl)); sizes[side] *= len(cl)
    m, a = G.crt_side(hs[0]); n, b = G.crt_side(hs[1]); M = m*n
    return M, sorted(n*((x*pow(n, -1, m)) % m) for x in a), sorted(m*((z*pow(m, -1, n)) % n) for z in b)
for ai, arm, (lo, hi) in ((0, 'r', (rlo, c-1)), (1, 't', (y, u))):
    groups, resid = [], []
    for p, m in PP:
        cl = proj[m][ai]
        if G.safe_add(groups, m, cl, 1000000): groups.append((m, cl))
        else: resid.append((m, cl))
    M, a, b = halves(groups)
    n, _, _ = G.count_interval(groups, lo, hi)
    dens = prod(len(proj[m][ai])/m for p, m in PP)
    with open(f'tab_{arm}.txt', 'w') as f:
        f.write(f"{A}\n{B}\n157\n{c}\n{y}\n{arm}\n{M}\n{len(a)}\n{len(b)}\n" + " ".join(map(str, a)) + "\n" + " ".join(map(str, b)) + f"\n{len(resid)}\n")
        for m, cl in resid: f.write(f"{m} {''.join('1' if x in set(cl) else '0' for x in range(m))}\n")
    print(f"{arm}-arm [{lo},{hi}] ({hi-lo+1} ints): M={M} |a|={len(a)} |b|={len(b)} groups={[m for m,_ in groups]} residual={[m for m,_ in resid]} "
          f"predicted CRT candidates {n}, expected strong slots ~{dens*(hi-lo+1):.4g}")
