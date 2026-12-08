"""Replay two physical small-omission wrong targets from the chain run (seed 302) with full data, independently of
the scanner: recompute sigma, F, G, J, z0, the passing outputs and all R372 side conditions from Q = M p."""
import sys, random
sys.argv = [sys.argv[0], "0", "302", "chain"]
exec(open("c16_14_small_omission.py").read().split('if __name__ == "__main__":')[0])
from sympy import factorint, isprime
rng = random.Random(302)
want = {1620: 9, 45730: 10}
for t in range(max(want) + 1):
    bl = random_chain(rng)
    if t not in want: continue
    M_bl = bl[:want[t]]
    M = prod(p**a for p, a in M_bl); S = [geo(p, a) for p, a in M_bl]; sM = prod(S); D = 105*M - 104*sM
    ext = [p for p, a in M_bl if p != 317]
    found = []
    for k in range(len(ext) + 1):
        for sub in combinations(ext, k):
            for c in range(5):
                G = prod(sub)*317**c; J = M//G
                if 105*J > D: continue
                z0 = (105*M - 157)*pow(G, -1, D) % D
                if not (1 <= z0 < 105*J) or gcd(J, z0) != 1: continue
                p = (105*M - 157 - G*z0)//D - 1
                if p < 943 or not isprime(p): continue
                found.append((G, J, z0, p))
    for G, J, z0, p in found:
        Q = M*p; sQ = sM*(p + 1); F = 104*sQ - 105*Q
        passing = [x for x in S if (F - 157) % x == 0]
        if not passing: continue
        print("control chain%d, rank %d (M) + last prime" % (t, len(M_bl)))
        print("  M blocks:", M_bl)
        print("  D_M = %d" % D)
        print("  p = %d (prime %s); Q = M p; F = 104 sigma(Q) - 105 Q = %d; F - 157 = %d" % (p, isprime(p), F, F - 157))
        print("  G = gcd(M, F - 157) = %d = %s; J = M/G = %d; 105 J <= D_M: %s" % (gcd(M, F - 157), factorint(G), J, 105*J <= D))
        print("  z0 = (F - 157)/G = %d; check z0 = (105M - 157) G^-1 mod D_M: %s" % ((F - 157)//G, (F - 157)//G == z0))
        print("  passing outputs %s, each = %s; product %d, lcm %d" % (passing, [factorint(x) for x in passing], prod(passing), lcm(*passing)))
        print("  R372 side conditions: p > 942, p != 631, p prime to M and sigma(M), gcd(p+1, 105*157*M) = 1, gcd(Q, sigma(Q)) = 1, gcd(sigma(Q), 105*157) = 1:",
              p > 942 and p != 631 and M % p and sM % p and gcd(p + 1, 105*157*M) == 1 and gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1)
        print("  relative primitivity at p (Q/p = M deficient): D_M > 0:", D > 0)
        print("  Lemma V: G lcm <= F - 157: %s;  (PB): G prod <= F - 157: %s;  margin (F-157)/(G prod) = %.3e"
              % (G*lcm(*passing) <= F - 157, G*prod(passing) <= F - 157, (F - 157)/(G*prod(passing))))
