"""C16.10 part 2: can the overlap term be dropped from the budget?  Exhaustive over passing patterns, per prefix.

For a prefix H (deficient, gcd(H, sigma(H)) = gcd(sigma(H), 105) = 1) and a last prime p not dividing H, Q = H p:
    F - 157 = 105H - 157 - D (p + 1),   D = 105H - 104 sigma(H) > 0.
At the deletion of p, G = gcd(H, F - 157) and Lambda = lcm of the passing outputs of H are coprime to D, so the
unexplained cofactor Z' = (F - 157)/(G Lambda) satisfies
    Z' = z0(G, Lambda) := (105H - 157) * (G Lambda)^(-1)  (mod D),   hence Z' >= z0 (or Z' >= D if z0 = 0).
The overlap-free ("product") budget  G * prod(passing S) <= F - 157  is equivalent to  O <= Z', O = prod S / Lambda.
So if O <= z0 for every possible (G, passing set), the product budget holds for EVERY last prime p, without
enumerating p.  G ranges over all divisors of H that are products of full exterior blocks and 317^c (c = 0..4);
passing sets range over all subsets of the outputs of H.
"""
from math import prod, gcd, lcm
from itertools import combinations
import sys
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
prefixes = {"H1": H1, "H2": H1 + [(88494327859513,1)], "H3": H1 + [(88494327859513,1),(100088415977033527,1)]}
for name, bl in prefixes.items():
    H = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sH = prod(S); D = 105*H - 104*sH
    assert D > 0 and gcd(H, sH) == 1 and gcd(sH, 105*157) == 1 and all(gcd(D, s) == 1 for s in S)
    T = (105*H - 157) % D
    # distinct lcms of output subsets, with the largest overlap O for each
    best_O = {1: 1}
    for k in range(1, len(S) + 1):
        for sub in combinations(S, k):
            L = lcm(*sub); O = prod(sub)//L
            if O > best_O.get(L, 0): best_O[L] = O
    ext = [p for p, a in bl if p != 317]
    Gs = []
    for k in range(len(ext) + 1):
        for sub in combinations(ext, k):
            for c in range(5): Gs.append(prod(sub) * 317**c)
    n = 0; worst = None   # smallest margin z0 / O
    for G in Gs:
        for L, O in best_O.items():
            GL = G*L
            z0 = (T * pow(GL, -1, D)) % D or D
            n += 1
            r = z0 / O
            if worst is None or r < worst[0]: worst = (r, G, L, O, z0)
    r, G, L, O, z0 = worst
    print("%s: D = %.3e; patterns (G, Lambda) = %d (|G| %d x |Lambda| %d); smallest z0/O = %.3e (z0 %.3e, O %d)"
          % (name, D, n, len(Gs), len(best_O), r, z0, O))
    print("   product budget G*prod(passing S) <= F - 157 holds for every last prime p:", r >= 1)
    sys.stdout.flush()
