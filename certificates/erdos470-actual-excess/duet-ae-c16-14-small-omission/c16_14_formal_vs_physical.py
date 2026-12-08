"""C16.14 correction (requested by the director, 59b32d09; example found by Terra I).

Proposition P item 4 produces a FORMAL integer p from (M, G): p = (105M - 157 - G z0)/D - 1 with
F(M, p) := 104 sigma(M)(p + 1) - 105 M p, and F(M, p) - 157 = G z0.  F(M, p) is the F of Q = M p only when
sigma(M p) = sigma(M)(p + 1), i.e. when p is prime and does not divide M.  This script lists EVERY formal inversion
with 105J <= D, z0 >= 1, gcd(J, z0) = 1 and p >= 1 on the recorded control prefixes and all their truncations, and
classifies each one:
  physical  : p prime, p not dividing M, (p > 942 or p = 631), p not dividing sigma(M), gcd(p + 1, 105*157*M) = 1
              (with the prefix conditions gcd(M, sigma M) = gcd(sigma M, 105*157) = 1 this is exactly the R372 support
              and side conditions for Q = M p);
  otherwise : the first failing condition.
For each physical one it recomputes sigma(Q) from the factorization and checks F(Q) - 157 = G z0 and
gcd(M, F(Q) - 157) = G.  For each composite p it prints sigma(p) against p + 1.  It also reports whether D divides
105M - 157 (z0 = 0), which is exactly the case where p = (104 sigma(M) - 157)/D gives F = 157 (a solution if p is a
fresh admissible prime), not a wrong target.
G runs over ALL divisors of M (not only whole blocks), since gcd(M, F - 157) need not be a union of blocks."""
from math import prod, gcd
from itertools import product
from sympy import isprime, factorint, divisor_sigma
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
H3 = H1 + [(88494327859513,1),(100088415977033527,1)]
C1 = [(317,4),(991,1),(997,1),(967,1),(1051,1),(1033,1),(1087,1),(2371,1),(10243,1)]
C2 = [(317,4),(1747,1),(997,1),(1087,1),(1471,1),(967,1),(1033,1),(1123,1),(2917,1),(829057,1)]
CHAINS = {"H1-H3": H3, "control1": C1, "control2": C2}
seen = set(); rows = []; zero = []
for cname, ch in CHAINS.items():
    for L in range(1, len(ch) + 1):
        bl = tuple(sorted(ch[:L]))
        if bl in seen: continue          # the same prefix reached in another order
        seen.add(bl)
        M = prod(p**a for p, a in bl); sM = prod(geo(p, a) for p, a in bl); D = 105*M - 104*sM
        if D <= 0: continue
        assert gcd(M, sM) == 1 and gcd(sM, 105*157) == 1
        if (105*M - 157) % D == 0: zero.append((cname, L))
        for exps in product(*[range(a + 1) for p, a in bl]):          # every divisor G of M
            G = prod(p**c for (p, a), c in zip(bl, exps)); J = M//G
            if 105*J > D: continue
            z0 = (105*M - 157)*pow(G, -1, D) % D
            if z0 == 0 or gcd(J, z0) != 1: continue
            p = (105*M - 157 - G*z0)//D - 1
            if p < 1: continue
            Ff = 104*sM*(p + 1) - 105*M*p
            assert Ff - 157 == G*z0 and gcd(M, Ff - 157) == G and z0 < 105*J
            whole = all(c in (0, a) for (q, a), c in zip(bl, exps))
            if not isprime(p): why = "composite p (sigma(p) = %d, p + 1 = %d)" % (divisor_sigma(p), p + 1) if p > 1 else "p = 1"
            elif M % p == 0: why = "p divides M"
            elif not (p > 942 or p == 631): why = "prime p = %d below 943 (not 631)" % p
            elif sM % p == 0: why = "p divides sigma(M)"
            elif gcd(p + 1, 105*157*M) != 1: why = "gcd(p + 1, 105*157*M) = %d" % gcd(p + 1, 105*157*M)
            else:
                why = "PHYSICAL"
                Q = M*p; sQ = prod(geo(q, a) for q, a in factorint(Q).items()); F = 104*sQ - 105*Q
                assert sQ == sM*(p + 1) and F - 157 == G*z0 and gcd(M, F - 157) == G
                assert gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1
            rows.append((cname, L, G, whole, J, z0, p, why))
print("prefixes (recorded chains and all truncations, deduplicated): %d" % len(seen))
print("prefixes with D | 105M - 157 (z0 = 0, the solution case): %s" % (zero or "none"))
print("formal inversions (105J <= D, 1 <= z0, gcd(J, z0) = 1, p >= 1): %d" % len(rows))
for r in rows:
    cname, L, G, whole, J, z0, p, why = r
    print("  %-9s rank %2d  G = %s%s  J %.3e  z0 %.3e  p = %d  -> %s" % (cname, L, factorint(G) or 1,
          "" if whole else " (partial block)", J, z0, p, why))
print("physical: %d; formal only: %d" % (sum(r[7] == "PHYSICAL" for r in rows), sum(r[7] != "PHYSICAL" for r in rows)))
