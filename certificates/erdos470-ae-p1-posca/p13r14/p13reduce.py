"""AE-P13 reduction for Q = H t^3 r (r+6) on the RANK-14 seed (director seeds[1]) (shift +157 in 104 sigma(Q) = 105 Q + 157).
Exact endpoints, local admissibility, two-coordinate cut and exact filtered slot counts.
count_interval/safe_add are imported unchanged from the director's gap6-split.py (cited)."""
import sys
from math import gcd, isqrt
import gap6_split_director as G
_n, H, S0, _lo = G.seeds[1]; assert _n == "rank14"
A, B = 104*S0, 105*H; d = B - A
sig3 = lambda t: (t+1)*(t*t+1)
def first_true(pred, lo):
    hi = lo + 1
    while not pred(hi): hi = lo + 2*(hi - lo)
    while lo + 1 < hi:
        m = (lo + hi)//2
        if pred(m): hi = m
        else: lo = m
    return hi
def last_true(pred, lo):
    assert pred(lo)
    hi = lo + 1
    while pred(hi): hi = lo + 2*(hi - lo)
    while lo + 1 < hi:
        m = (lo + hi)//2
        if pred(m): lo = m
        else: hi = m
    return lo
# 1. deficiency of the prefix H t^3: B t^3 > A sigma(t^3)  (otherwise LHS-RHS >= B t^3 (2r+7) > 157)
y3 = first_true(lambda t: B*t**3 > A*sig3(t), A//d - 5)
# 2. r lower end: T_r = B r(r+6) - A(r+1)(r+7) > 0 is forced (A sigma(t^3)(r+1)(r+7) > B t^3 r(r+6) and sigma(t^3)/t^3 > 1 ... ) 
#    exact: equation => A(r+1)(r+7) sigma(t^3) = B t^3 r(r+6)+157 and sigma(t^3)/t^3 < y3/(y3-1) is NOT needed for the lower end;
#    lower end: B t^3 > A sigma(t^3) => A(r+1)(r+7) > B r(r+6) * (A sigma/B t^3)^-1 ... use: (r+1)(r+7)/(r(r+6)) = B t^3/(A sigma(t^3)) + 157/(A sigma r(r+6)) < B/A * 1 + tiny
#    so A(r+1)(r+7) < B r(r+6) + 157/sigma(t^3)  =>  T_r > -1 => T_r >= 0, and T_r = 0 impossible (then 157 = A(r+1)(r+7)(sigma-t^3)... >157).
r_lo = first_true(lambda r: B*r*(r+6) - A*(r+1)*(r+7) > 0, 2*(A//d) - 10)
# 3. r upper end at t >= y3: sigma(t^3)/t^3 <= sigma(y3^3)/y3^3 (decreasing), so
#    A sigma(y3^3)(r+1)(r+7) >= B y3^3 r(r+6) + 157 * (y3^3/t^3)... exact necessary: A sigma(y3^3)(r+1)(r+7) > B y3^3 r(r+6)
Sy, Py = A*sig3(y3), B*y3**3
r_hi = last_true(lambda r: Sy*(r+1)*(r+7) > Py*r*(r+6), r_lo)
print(f"y3 = {y3}  (a=2 y = {A//d+2});  r_lo = {r_lo};  r_hi(t=y3) = {r_hi}  ({len(str(r_hi))} digits)")
assert B*y3**3 > A*sig3(y3) and not B*(y3-1)**3 > A*sig3(y3-1)
# 4. local admissibility (pure physical output conditions), as residue sets
def phys(p):
    tt = [t for t in range(p) if t % p and (p not in FORBP or (sig3(t)) % p)]
    rr = [r for r in range(p) if r % p and (r+6) % p and (p not in FORBP or ((r+1)*(r+7)) % p)]
    return tt, rr
FORBP = {3, 5, 7, 157} | {317, 631, 1319, 1423, 1447, 1453, 1471, 1531, 1543} | set(G.added)
for p in (3, 5, 7, 317, 157):
    tt, rr = phys(p)
    print(f"   physical mod {p}: t in {len(tt)} classes" + (f" {tt}" if p < 10 else "") + f"; r in {len(rr)} classes" + (f" {rr}" if p < 10 else ""))
# 5. local projection of the exact equation (a=3), as in the director's projection() but sigma(t^3)
def projection3(prime, modulus):
    tcl, rcl = set(), set()
    for r in range(modulus):
        if (r*(r+6)) % prime == 0: continue
        for t in range(1, modulus):
            if t % prime == 0: continue
            out = sig3(t)*(r+1)*(r+7)
            if (H*105*157) % prime == 0 and out % prime == 0: continue
            if (A*out - B*pow(t, 3, modulus)*r*(r+6) - 157) % modulus == 0:
                rcl.add(r); tcl.add(t)
    return sorted(rcl), sorted(tcl)
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
proj = {m: projection3(p, m) for p, m in PP}
for m in (8, 9, 25, 49, 13):
    print(f"   equation projection mod {m}: r classes {len(proj[m][0])}, t classes {len(proj[m][1])}" + (f"  r={proj[m][0]} t={proj[m][1]}" if m <= 9 else ""))
empty = [m for m in proj if not proj[m][0] or not proj[m][1]]
print("   moduli with an empty projection (would exclude a=3):", empty)
# 6. two-coordinate cut at c and the t-arm endpoint u(c)
def u_of(c):
    Pc, Tc = A*(c+1)*(c+7), B*c*(c+6) - A*(c+1)*(c+7)
    return last_true(lambda t: Tc*t**3 < Pc*(t*t+t+1), y3)
def arm_counts(c, cap=220000):
    u = u_of(c); res = []
    for arm, (lo, hi) in enumerate(((r_lo, c-1), (y3, u))):
        groups = []
        for p, m in PP:
            cl = proj[m][arm]
            if G.safe_add(groups, m, cl, cap): groups.append((m, cl))
        n, per, sizes = G.count_interval(groups, lo, hi)
        res.append((lo, hi, n, per))
    return res
if __name__ == '__main__':
    best = None
    for k in (5,):
        c = (5*A + 2*d - 1)//(2*d)
        (rl, rh, nr, pr), (tl, th, nt, pt) = arm_counts(c)
        print(f"cut c=ceil(5A/(2d)) [k=5/2]={c}: r-arm r in [{rl},{rh}] ({rh-rl+1} ints) slots {nr} (period {pr});  t-arm t in [{tl},{th}] ({th-tl+1} ints) slots {nt} (period {pt});  total {nr+nt}")
        if best is None or nr + nt < best[0]: best = (nr + nt, k, c, nr, nt)
    print("BEST CUT", best)
