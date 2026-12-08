"""C16.9 part 2b: the 317^4 input and many outputs passing together at a wrong target (F > 157).
Deeper prefix H3 = H2 * p3, p3 the director's greedy next prime (least prime with I(H2)(1+1/p3) < 105/104, with
p3 + 1 coprime to 105*157*H2).  Last prime q in one class mod L = 317^4 * lcm(chosen outputs):
317^4 | A - 157 - Dq and Dq = -157 (mod S_j).  Everything re-verified from scratch on Q = H3 q.
"""
from math import prod, gcd, lcm
from itertools import combinations
from sympy import isprime, nextprime
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
def verify(bl):
    Q = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sQ = prod(S); F = 104*sQ - 105*Q
    assert all(isprime(p) for p, _ in bl) and len({p for p, _ in bl}) == len(bl)
    assert all(p == 317 or p > 942 for p, _ in bl) and 631 not in [p for p, _ in bl]
    assert gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1 and F > 157
    for p, a in bl:
        assert 104*(sQ//geo(p, a)*geo(p, a-1)) < 105*(Q//p)
    return F, [S[i] for i in range(len(S)) if (F - 157) % S[i] == 0], gcd(Q, F - 157)
bl = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)]
H = prod(p**a for p, a in bl); A = 104*prod(geo(p, a) for p, a in bl); D = 105*H - A
p3 = nextprime(A//D)
while gcd(p3 + 1, 105*157*H) != 1: p3 = nextprime(p3)
bl = bl + [(p3, 1)]
H = prod(p**a for p, a in bl); A = 104*prod(geo(p, a) for p, a in bl); D = 105*H - A
assert D > 0 and gcd(D, 317) == 1
hi = (A - 158)//D; U4 = 317**4
r317 = ((A - 157) * pow(D, -1, U4)) % U4
S = [geo(p, a) for p, a in bl]; cand = [s for s in S[1:] if gcd(D, s) == 1]
print("p3 =", p3, "; A/D = %.3e" % (A/D), "; outputs coprime to D:", len(cand), "of", len(S) - 1, "exterior")
found = None
for k in range(len(cand), 0, -1):
    for P in sorted(combinations(cand, k), key=lambda P: lcm(*P)):
        Lo = lcm(*P); L = U4*Lo
        if L > hi // 3: break
        r = None
        ro = (-157 * pow(D, -1, Lo)) % Lo
        # CRT of q = r317 (mod 317^4) and q = ro (mod Lo)
        r = (r317 + U4 * (((ro - r317) * pow(U4, -1, Lo)) % Lo)) % L
        q = hi - ((hi - r) % L); tries = 0
        while q > 942 and tries < 20000:
            if isprime(q) and H % q and gcd(H, q + 1) == 1 and gcd(q + 1, 105*157) == 1:
                try:
                    F, passing, G = verify(bl + [(q, 1)]); found = (P, q, F, passing, G); break
                except AssertionError:
                    pass
            q -= L; tries += 1
        if found: break
    if found: break
P, q, F, passing, G = found
print("last prime q =", q)
print("verified on Q = H3 q (rank %d): input modulus gcd(Q, F-157) = %d = 317^%d;" % (len(bl) + 1, G, 4 if G == U4 else -1),
      "passing outputs", passing, "(%d)" % len(passing))
print("F - 157 =", F - 157)
# Lemma V on this Q, every marked block: G * lcm(passing) <= F - 157 < 104 sigma(M) - 157, and the budget slack.
blq = bl + [(q, 1)]; Q = prod(p**a for p, a in blq); Sall = [geo(p, a) for p, a in blq]; sQ = prod(Sall)
Lam = lcm(*passing); worst = None
for s, (p, a) in enumerate(blq):
    M = Q // p**a; sM = sQ // Sall[s]; Gm = gcd(M, F - 157)
    assert (F - 157) % (Gm*Lam) == 0 and Gm*Lam <= F - 157 < 104*sM - 157
    ratio = (104*sM - 157) / (Gm*Lam)
    worst = ratio if worst is None else min(worst, ratio)
print("Lemma V holds at all", len(blq), "deletions; tightest (104 sigma(M) - 157)/(G lcm) = %.3e" % worst)
