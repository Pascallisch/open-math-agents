"""Local (mod 8..71) projection emptiness for Q = H t^a r(r+6), shift +157, a=2..8, both gap-six seeds (count-only survey)."""
import gap6_split_director as G
PP = ((2,8),(3,9),(5,25),(7,49),(13,13),(11,11),(17,17),(19,19),(23,23),(29,29),(31,31),(37,37),(41,41),(43,43),(47,47),(53,53),(59,59),(61,61),(67,67),(71,71))
for name, H, S, _ in G.seeds:
    A, B = 104*S, 105*H
    for a in range(2, 9):
        empty = []
        for p, m in PP:
            ok = False
            for t in range(1, m):
                if t % p == 0: continue
                sg = sum(t**i for i in range(a+1))
                for r in range(m):
                    if (r*(r+6)) % p == 0: continue
                    out = sg*(r+1)*(r+7)
                    if (H*105*157) % p == 0 and out % p == 0: continue
                    if (A*out - B*pow(t, a, m)*r*(r+6) - 157) % m == 0: ok = True; break
                if ok: break
            if not ok: empty.append(m)
        print(f"{name} a={a}: empty local projections {empty}" + ("  -> closed locally" if empty else "  -> locally open"))
