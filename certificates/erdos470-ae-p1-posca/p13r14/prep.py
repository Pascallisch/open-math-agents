"""Write C tables for one arm: two CRT half-lists (as in the director's count_interval) plus residual per-modulus filters.
usage: prep.py ARM(r|t) OUT [toy t0 r0]   (toy: no local filters, all integers)"""
import sys
from math import prod
import gap6_split_director as G
import p13reduce as R  # rank-14 version in this directory
from p13arms import Eq, toy
def halves(groups):
    hs = [[], []]; sizes = [1, 1]
    for q, cl in sorted(groups, key=lambda row: len(row[1]), reverse=True):
        side = sizes.index(min(sizes)); hs[side].append((q, cl)); sizes[side] *= len(cl)
    m, a = G.crt_side(hs[0]); n, b = G.crt_side(hs[1]); M = m*n
    a = sorted(n*((x*pow(n, -1, m)) % m) for x in a); b = sorted(m*((y*pow(m, -1, n)) % n) for y in b)
    return M, a, b
def write(out, A, B, C, cut, y, arm, M, a, b, resid):
    with open(out, 'w') as f:
        f.write(f"{A}\n{B}\n{C}\n{cut}\n{y}\n{arm}\n{M}\n{len(a)}\n{len(b)}\n")
        f.write(" ".join(map(str, a)) + "\n" + " ".join(map(str, b)) + "\n")
        f.write(f"{len(resid)}\n")
        for m, cl in resid:
            mask = ['0']*m
            for x in cl: mask[x] = '1'
            f.write(f"{m} {''.join(mask)}\n")
if __name__ == '__main__':
    arm, out = sys.argv[1], sys.argv[2]; ai = 0 if arm == 'r' else 1
    if len(sys.argv) > 3:
        t0, r0 = int(sys.argv[4]), int(sys.argv[5]); A, B = toy(t0, r0); E = Eq(A, B)
        write(out, A, B, 157, E.c, E.y, arm, 1, [0], [0], [])
        print(f"toy y={E.y} rlo={E.rlo} c={E.c} u={E.u}")
    else:
        E = Eq(R.A, R.B, 157, (5, 2))
        groups, resid = [], []
        for p, m in R.PP:
            cl = R.proj[m][ai]
            if G.safe_add(groups, m, cl, 1000000): groups.append((m, cl))
            else: resid.append((m, cl))
        M, a, b = halves(groups)
        write(out, R.A, R.B, 157, E.c, E.y, arm, M, a, b, resid)
        print(f"trap arm={arm} cut c={E.c} y={E.y} rlo={E.rlo} u={E.u} M={M} |a|={len(a)} |b|={len(b)} groups={[m for m,_ in groups]} residual={[m for m,_ in resid]}")
