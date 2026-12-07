"""Independent checks for rank-14 a=2 tables.  (1) brute-force local projections from my own formulation (not the director's
projection()): pairs (t,r) mod m, t,r,r+6 prime to p (fresh primes > 71), and for p | 105*157 (here 3,5,7) p does not
divide sigma(t^2)(r+1)(r+7) [since 104 sigma(Q) == 157 mod p]; compare with the class sets written to tab_r/tab_t
(CRT lists via a random sample + exact class count, residual masks exactly).  (2) usage: check2.py slice ARM LO HI ->
pure-Python strong-slot count on a slice (weak classes mod 8*9*25*49*13*11, then the other 14 moduli)."""
import sys, random
from math import prod
import gap6_split_director as G
name, H, S, _ = G.seeds[1]; A, B = 104*S, 105*H
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
def brute(p, m):
    pr, pt = set(), set()
    for t in range(m):
        if t % p == 0: continue
        for r in range(m):
            if r % p == 0 or (r+6) % p == 0: continue
            if p in (3, 5, 7) and ((t*t+t+1)*(r+1)*(r+7)) % p == 0: continue
            if (A*(t*t+t+1)*(r+1)*(r+7) - B*t*t*r*(r+6) - 157) % m == 0: pr.add(r); pt.add(t)
    return pr, pt
P = {m: brute(p, m) for p, m in PP}
if len(sys.argv) > 1 and sys.argv[1] == 'slice':
    arm = sys.argv[2]; ai = 0 if arm == 'r' else 1; lo, hi = int(sys.argv[3]), int(sys.argv[4])
    weak = [8, 9, 25, 49, 13, 11]; Mw = prod(weak)
    cls = [x for x in range(Mw) if all(x % m in P[m][ai] for m in weak)]
    tabs = [(m, bytes(1 if i in P[m][ai] else 0 for i in range(m))) for p, m in PP if m not in weak]
    cnt = 0; base = lo - lo % Mw
    while base <= hi:
        for cc in cls:
            v = base + cc
            if lo <= v <= hi and all(tb[v % m] for m, tb in tabs): cnt += 1
        base += Mw
    print(f"python strong slots arm={arm} lo={lo} hi={hi}: {cnt}"); sys.exit()
bad = 0
for p, m in PP:
    g = G.projection(A, B, H, p, m); ok = set(g[0]) == P[m][0] and set(g[1]) == P[m][1]; bad += not ok
    print(m, "r", len(P[m][0]), "t", len(P[m][1]), "match director projection" if ok else "MISMATCH")
for f, ai in (("tab_r.txt", 0), ("tab_t.txt", 1)):
    L = open(f).read().split("\n"); M = int(L[6]); a = list(map(int, L[9].split())); b = list(map(int, L[10].split())); nres = int(L[11])
    masks = {int(x.split()[0]): x.split()[1] for x in L[12:12+nres]}
    for m, s in masks.items(): bad += set(i for i, ch in enumerate(s) if ch == '1') != P[m][ai]
    grp = [m for p, m in PP if m not in masks]
    random.seed(2)
    for _ in range(5000):
        v = (random.choice(a) + random.choice(b)) % M
        bad += any(v % m not in P[m][ai] for m in grp)
    exp = prod(len(P[m][ai]) for m in grp); bad += (len(a)*len(b) != exp) + (M != prod(grp)) + (len(set(x % M for x in [a[i]+b[j] for i in range(0, len(a), max(1,len(a)//300)) for j in range(0, len(b), max(1,len(b)//300))])) != len([1 for i in range(0, len(a), max(1,len(a)//300)) for j in range(0, len(b), max(1,len(b)//300))]))
    print(f, "M", "ok" if M == prod(grp) else "BAD", "classes", len(a)*len(b), "expected", exp, "masks", sorted(masks))
print("ALL OK" if bad == 0 else "BAD", bad)
