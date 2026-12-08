"""C16.11 (self-selected): Lemma Z margins across a sample of greedy prefixes.
Prefix H = 317^4 times admissible primes (> 942, not 631, p+1 coprime to 105*157*H, gcd(H, sigma(H)) = 1) adjoined
from a random start while I(H) < 105/104, then k extra greedy steps (least admissible prime above A/D).
For each H: every divisor G of H (exterior subsets x 317^c) and every output subset; z0 = (105H-157)(G Lambda)^-1
mod D; margin = min z0/O.  margin >= 1 means the overlap-free budget (PB) holds for every last block p on H.
Records also D and the count N of (G, Lambda) pairs, to compare the margin with the heuristic D/N.
"""
from math import prod, gcd, lcm
from itertools import combinations
from sympy import nextprime
import random, sys
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
def admissible(p, bl):
    H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
    return p != 631 and H % p and gcd(p + 1, 105*157*H) == 1 and sH % p
def margin(bl):
    H = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sH = prod(S); D = 105*H - 104*sH
    assert D > 0 and gcd(H, sH) == 1 and gcd(sH, 105*157) == 1
    R = (105*H - 157) % D
    bestO = {1: 1}
    for k in range(1, len(S) + 1):
        for sub in combinations(S, k):
            L = lcm(*sub); O = prod(sub)//L
            if O > bestO.get(L, 0): bestO[L] = O
    ext = [p for p, a in bl if p != 317]
    invG = []
    for k in range(len(ext) + 1):
        for sub in combinations(ext, k):
            for c in range(5): invG.append(pow(prod(sub)*317**c, -1, D))
    worst = None
    for L, O in bestO.items():
        cL = R * pow(L, -1, D) % D
        for iG in invG:
            z0 = cL * iG % D or D
            r = z0 / O
            if worst is None or r < worst[0]: worst = (r, L, O, z0, iG)
    DETAIL.append((bl, worst, D))
    return D, len(invG)*len(bestO), worst[0]
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 20261208)
ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 60
rows = []
DETAIL = []
for t in range(ntrial):
    bl = [(317, 4)]; p = 943 + random.randrange(0, 200)
    while True:
        p = nextprime(p + random.randrange(0, 6))
        if not admissible(p, bl): continue
        H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
        if 104*sH*(p+1) < 105*H*p: bl.append((p, 1))
        else: break
    extra = random.randrange(0, 4)
    for _ in range(extra):
        H = prod(b**a for b, a in bl); A = 104*prod(geo(b, a) for b, a in bl); D = 105*H - A
        q = nextprime(A//D)
        while not admissible(q, bl): q = nextprime(q)
        bl.append((q, 1))
    if len(bl) > 10: print("skip rank", len(bl)); continue
    D, N, w = margin(bl)
    rows.append((len(bl), extra, D, N, w))
    print("rank %2d extra %d  D %.2e  pairs %8d  margin %.3e  margin*N/D %.3e" % (len(bl), extra, D, N, w, w*N/D))
    sys.stdout.flush()
bl, (r, L, O, z0, iG), D = min(DETAIL, key=lambda t: t[1][0])
G = pow(iG, -1, D)
print("tightest prefix:", bl)
print("  argmin: G =", G, "Lambda =", L, "O =", O, "z0 =", z0, "D =", D)
print("prefixes:", len(rows), " min margin %.3e" % min(r[4] for r in rows), " all margins >= 1:", all(r[4] >= 1 for r in rows))
