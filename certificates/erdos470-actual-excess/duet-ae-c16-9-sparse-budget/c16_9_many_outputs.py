"""C16.9 part 2: Q = H q in the authorized support with F(Q) > 157 and many passing outputs at target 157.
For a deficient prefix H (A = 104 sigma(H), D = 105H - A > 0) and a last prime q, F(Hq) - 157 = A - 157 - Dq, and
the output S_j of a block of H passes iff D q = -157 (mod S_j).  So q runs over one class mod L = lcm of the chosen
S_j (needs gcd(D, L) = 1) inside 942 < q < (A - 157)/D.  For each prefix, find the largest set of outputs admitting a
prime q, then verify everything on the completed Q from scratch.
"""
from math import prod, gcd, lcm
from itertools import combinations
from sympy import isprime
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
def verify(bl):
    Q = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sQ = prod(S); F = 104*sQ - 105*Q
    assert all(isprime(p) for p, _ in bl) and len({p for p, _ in bl}) == len(bl)
    assert all(p == 317 or p > 942 for p, _ in bl) and 631 not in [p for p, _ in bl]
    assert gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1 and F > 157
    for p, a in bl:   # every single-prime deletion is 105/104-deficient (strict primitivity in the team's sense)
        assert 104*(sQ//geo(p, a)*geo(p, a-1)) < 105*(Q//p)
    passing = [S[i] for i in range(len(S)) if (F - 157) % S[i] == 0]
    return F, passing, gcd(Q, F - 157)
prefixes = {
 "H1 (director's prefix to 173592403)": [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)],
 "H2 (H1 times 88494327859513)": [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)],
}
for name, bl in prefixes.items():
    H = prod(p**a for p, a in bl); A = 104*prod(geo(p, a) for p, a in bl); D = 105*H - A
    assert D > 0
    hi = (A - 158)//D
    S = [geo(p, a) for p, a in bl]; cand = [s for s in S if gcd(D, s) == 1]
    best = None
    for k in range(len(cand), 0, -1):
        for P in sorted(combinations(cand, k), key=lambda P: lcm(*P)):
            L = lcm(*P)
            if L > hi // 3: continue
            r = (-157 * pow(D, -1, L)) % L
            q = hi - ((hi - r) % L)
            tries = 0
            while q > 942 and tries < 20000:
                if isprime(q) and H % q and gcd(H, q + 1) == 1 and gcd(q + 1, 105*157) == 1:
                    try:
                        F, passing, G = verify(bl + [(q, 1)])
                        best = (k, P, q, F, passing, G); break
                    except AssertionError:
                        pass
                q -= L; tries += 1
            if best: break
        if best: break
    k, P, q, F, passing, G = best
    print(name, ": A/D = %.3e" % (A/D), "; outputs coprime to D:", len(cand))
    print("  last prime q =", q, "; forced passing outputs", list(P))
    print("  verified on Q = H q: F - 157 =", F - 157, "; passing outputs", passing, "(", len(passing), "of", len(bl) + 1, ")",
          "; input modulus gcd(Q, F-157) =", G)
