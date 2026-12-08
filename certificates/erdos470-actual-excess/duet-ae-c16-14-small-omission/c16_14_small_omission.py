"""C16.14: wrong targets with a small omission J at a singleton deletion are parametrized by G.

Setting (C16.10): Q = M p, p a singleton block, M deficient (D = 105M - 104 sigma(M) > 0), gcd(M, sigma(M)) = 1,
gcd(sigma(M), 105) = 1, F = 104 sigma(Q) - 105Q, G = gcd(M, F - 157), J = M/G, Z = (F - 157)/G.
(i)  F - 157 = 105M - 157 - D(p+1) < 105M, so Z < 105J  (for F > 157).
(ii) gcd(G, D) = 1 and G Z = 105M - 157 (mod D), so Z = z0(G) := (105M - 157) G^-1 mod D  (mod D).
Hence if 105J <= D then Z = z0(G) exactly and p + 1 = (105M - 157 - G z0)/D: at most ONE wrong target per (M, G).
Conversely, for any G | M (whole blocks) with z0 >= 1, the integer p := (105M - 157 - G z0)/D - 1 gives
F - 157 = G z0 and gcd(M, F - 157) = G gcd(J, z0); it is a wrong target with omission exactly J iff gcd(J, z0) = 1
and p >= 1.  The passing outputs of M are exactly the outputs dividing z0 (they are prime to G).
This script lists every such (M, G) with 105J <= D on the recorded prefixes, their truncations and a random sample,
recomputes F from Q = M p directly, and tests p for the R372 side conditions.
Usage: python3 c16_14_small_omission.py [n_random] [seed] [greedy|set|chain]
"""
from math import prod, gcd, lcm
from itertools import combinations
from sympy import nextprime, isprime
import random, sys
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
def admissible(p, bl):
    H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
    return p != 631 and H % p and gcd(p + 1, 105*157*H) == 1 and sH % p
def greedy_extend(bl):
    H = prod(b**a for b, a in bl); A = 104*prod(geo(b, a) for b, a in bl); D = 105*H - A
    q = nextprime(A//D)
    while not admissible(q, bl): q = nextprime(q)
    return bl + [(q, 1)]
def random_prefix(rng, maxrank=11):
    bl = [(317, 4)]; p = 943 + rng.randrange(0, 2000)
    while True:
        p = nextprime(p + rng.randrange(0, 6))
        if not admissible(p, bl): continue
        H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
        if 104*sH*(p+1) < 105*H*p: bl.append((p, 1))
        else: break
        if len(bl) >= maxrank: break
    return bl
SEEN = set()
def random_set(rng):
    """Non-greedy prefix: 317^4 times k admissible primes drawn from a wide range, kept deficient."""
    bl = [(317, 4)]; k = rng.randrange(1, 8); tries = 0
    while len(bl) < k + 1 and tries < 200:
        tries += 1
        p = nextprime(rng.randrange(943, 10**rng.randrange(4, 9)))
        if not admissible(p, bl): continue
        H = prod(b**a for b, a in bl); sH = prod(geo(b, a) for b, a in bl)
        if 104*sH*(p+1) < 105*H*p: bl.append((p, 1))
    return bl
def random_chain(rng):
    """Prefix built by adjoining, at each step, the first admissible prime above (1 + eps) A/D with eps log-uniform
    in [1e-4, 1]: stays deficient (p > A/D) and approaches 105/104 (deficit shrinks by about eps/(1+eps) per step)
    without the greedy choice."""
    bl = [(317, 4)]; k = rng.randrange(2, 10)
    while len(bl) < k + 1:
        H = prod(b**a for b, a in bl); A = 104*prod(geo(b, a) for b, a in bl); D = 105*H - A
        lo = max(943, A//D + 1); p = nextprime(lo + int(lo * 10**(-4*rng.random())))
        while not admissible(p, bl): p = nextprime(p)
        bl.append((p, 1))
    return bl
STATS = {"prefixes": 0, "G_small": 0, "z0_ok": 0, "exact_G": 0, "p_ge_2": 0, "p_prime": 0, "physical": 0}
HITS = []
PASSANY = []
def scan(bl, tag):
    M = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sM = prod(S); D = 105*M - 104*sM
    if not (D > 0 and gcd(M, sM) == 1 and gcd(sM, 105*157) == 1) or M in SEEN: return
    SEEN.add(M)
    STATS["prefixes"] += 1
    R = (105*M - 157) % D
    ext = [p for p, a in bl if p != 317]; e317 = dict(bl).get(317, 0)
    for k in range(len(ext) + 1):
        for sub in combinations(ext, k):
            for c in range(e317 + 1):
                G = prod(sub) * 317**c; J = M//G
                if 105*J > D: continue
                STATS["G_small"] += 1
                z0 = R * pow(G, -1, D) % D
                if not (1 <= z0 < 105*J): continue
                STATS["z0_ok"] += 1
                if gcd(J, z0) != 1: continue
                STATS["exact_G"] += 1
                num = 105*M - 157 - G*z0
                assert num % D == 0
                p = num//D - 1
                if p < 2: continue
                STATS["p_ge_2"] += 1
                F = 104*sM*(p + 1) - 105*M*p           # direct, from Q = M p (geometric sum for p)
                assert F - 157 == G*z0 and gcd(M, F - 157) == G
                passing = [x for x in S if (F - 157) % x == 0]
                assert all(z0 % x == 0 for x in passing)
                pb = G*prod(passing) <= F - 157
                lv = G*(lcm(*passing) if passing else 1) <= F - 157
                prime = isprime(p)
                if passing: STATS["passing_any_p"] = STATS.get("passing_any_p", 0) + 1; PASSANY.append((tag, G, J, D, z0, p, prime, passing))
                if not prime: continue
                STATS["p_prime"] += 1
                phys = (p > 942 and p != 631 and M % p != 0 and sM % p != 0 and gcd(p + 1, 105*157*M) == 1)
                STATS["physical"] += phys
                HITS.append(dict(tag=tag, rank=len(bl), M_blocks=bl, G=G, J=J, D=D, z0=z0, p=p, physical=phys,
                                 passing=passing, outp=(F - 157) % (p + 1) == 0, PB=pb, LemmaV=lv))
if __name__ == "__main__":
    nrand = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261208
    H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
    H2 = H1 + [(88494327859513,1)]; H3 = H2 + [(100088415977033527,1)]
    T0 = [(317,4),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1093,1),(1597,1),(49537,1),(321167263,1)]
    named = [("H", H3), ("T", T0)]
    for name, bl in named:                       # every truncation of the recorded chains
        for r in range(2, len(bl) + 1): scan(bl[:r], "%s[:%d]" % (name, r))
    bl = T0
    for i in range(5):                           # the C16.11 deep push
        bl = greedy_extend(bl); scan(bl, "T+%d" % (i + 1))
    rng = random.Random(seed)
    mode = sys.argv[3] if len(sys.argv) > 3 else "greedy"
    for t in range(nrand):
        if mode == "greedy":
            bl = random_prefix(rng)
            for r in range(2, len(bl) + 1): scan(bl[:r], "rand%d[:%d]" % (t, r))
        elif mode == "chain":
            bl = random_chain(rng)
            for r in range(2, len(bl) + 1): scan(bl[:r], "chain%d[:%d]" % (t, r))
        else:
            scan(random_set(rng), "set%d" % t)
    print("stats:", STATS)
    print("exact-G wrong targets (any integer p) with a passing output:", len(PASSANY))
    for t in PASSANY: print("  %s G=%d J=%.3e D=%.2e z0=%d p=%d prime=%s passing=%s" % t)
    print("prime p (all are genuine wrong targets Q = M p with omission exactly J; 'physical' = R372 side conditions):")
    for h in sorted(HITS, key=lambda h: h["J"]):
        if not (h["physical"] or h["passing"]): continue
        print("  %-14s rank %2d  J %-.3e (J=%s)  D %.2e  z0 %d  p %d (%d digits)  physical %s  passing %s  out(p+1) %s  PB %s  LemmaV %s"
              % (h["tag"], h["rank"], h["J"], h["J"] if h["J"] < 10**12 else "big", h["D"], h["z0"], h["p"], len(str(h["p"])),
                 h["physical"], h["passing"], h["outp"], h["PB"], h["LemmaV"]))
