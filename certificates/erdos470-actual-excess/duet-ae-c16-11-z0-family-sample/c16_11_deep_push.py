"""C16.11 deep-greedy push: Lemma Z margin min z0/O on deeper greedy extensions of the tightest sampled prefix.
Exhaustive over every divisor G of H and every subset of outputs (as in c16_11_z0_family_sample.py), with gmpy2.
margin >= 1 means the overlap-free budget (PB) holds for every last block on that prefix.
"""
from math import prod, gcd, lcm
from itertools import combinations
from sympy import nextprime
import gmpy2, sys, time
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
def admissible(p, bl):
    H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
    return p != 631 and H % p and gcd(p + 1, 105*157*H) == 1 and sH % p
def extend(bl):
    H = prod(b**a for b, a in bl); A = 104*prod(geo(b, a) for b, a in bl); D = 105*H - A
    q = nextprime(A//D)
    while not admissible(q, bl): q = nextprime(q)
    return bl + [(q, 1)]
def margin(bl):
    H = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sH = prod(S); D = 105*H - 104*sH
    assert D > 0 and gcd(H, sH) == 1 and gcd(sH, 105*157) == 1
    Dm = gmpy2.mpz(D); R = gmpy2.mpz((105*H - 157) % D)
    bestO = {1: 1}
    for k in range(1, len(S) + 1):
        for sub in combinations(S, k):
            L = lcm(*sub); O = prod(sub)//L
            if O > bestO.get(L, 0): bestO[L] = O
    ext = [p for p, a in bl if p != 317]
    invG = [gmpy2.invert(gmpy2.mpz(prod(sub)*317**c), Dm) for k in range(len(ext) + 1)
            for sub in combinations(ext, k) for c in range(5)]
    worst = None
    for L, O in bestO.items():
        cL = R * gmpy2.invert(gmpy2.mpz(L), Dm) % Dm
        zmin = min((cL * iG) % Dm or Dm for iG in invG)
        r = int(zmin) / O
        if worst is None or r < worst[0]: worst = (r, O)
    return D, len(invG)*len(bestO), worst
base = [(317, 4), (991, 1), (997, 1), (1033, 1), (1051, 1), (1087, 1), (1093, 1), (1597, 1), (49537, 1), (321167263, 1)]
bl = base
for step in range(6):
    t = time.time(); D, N, (r, O) = margin(bl)
    print("rank %d (last prime of %d digits): D %.3e, pairs %d, margin %.3e (O %d), %.0fs" % (len(bl), len(str(bl[-1][0])), D, N, r, O, time.time() - t))
    sys.stdout.flush()
    bl = extend(bl)
