"""C16.9 budget inequality at target 157 (actual excess 942 for N = 315Q), checked on exact integers.

Lemma V. Q odd, gcd(Q, sigma(Q)) = 1, F = 104 sigma(Q) - 105 Q > 0, and for a block p*^a* of Q the deletion
Q/p* is 105/104-deficient.  M = Q/p*^a*, G = gcd(M, F - 157), S_i = sigma(p_i^a_i), O = prod S_i / lcm S_i over all
blocks, Fail = prod of S_i (all blocks) with S_i not dividing F - 157.  If F != 157 and some output passes, then
    G * lcm(passing S_i) <= F - 157 < 104 sigma(M) - 157,
and hence  G * S_* < 104 * O * Fail  when S_* passes, and  G < 104 * O_* * Fail_*  (block * excluded) otherwise.
This script checks every displayed inequality, for every choice of marked block, on
 (1) the director's E942 control, and (2) a generated family of near-threshold Q in the authorized support.
"""
from math import gcd, lcm, prod
from sympy import isprime, nextprime
import random

def geo(p, a): return (p**(a+1) - 1)//(p - 1)

def analyse(blocks):
    Q = prod(p**a for p, a in blocks); S = [geo(p, a) for p, a in blocks]; sQ = prod(S)
    F = 104*sQ - 105*Q
    assert gcd(Q, sQ) == 1 and F > 0
    out = []
    passing = [i for i in range(len(S)) if (F - 157) % S[i] == 0]
    for s, (p, a) in enumerate(blocks):
        # relative primitivity at this deletion: Q/p deficient
        sQp = sQ // S[s] * geo(p, a - 1); Qp = Q // p
        if not 104*sQp < 105*Qp: continue
        M = Q // p**a; sM = sQ // S[s]
        assert F == 104*sM + p*(104*sQp - 105*Qp)          # exact remainder identity
        G = gcd(M, F - 157)
        P = [i for i in passing]
        if F == 157 or not P: out.append((p, None)); continue
        Lam = lcm(*[S[i] for i in P])
        assert (F - 157) % (G*Lam) == 0 and G*Lam <= F - 157 < 104*sM - 157
        if s in P:
            O = prod(S)//lcm(*S); Fail = prod(S[i] for i in range(len(S)) if i not in P)
            lhs, rhs = G*S[s], 104*O*Fail
        else:
            Sx = [S[i] for i in range(len(S)) if i != s]
            O = prod(Sx)//lcm(*Sx); Fail = prod(S[i] for i in range(len(S)) if i not in P and i != s)
            lhs, rhs = G, 104*O*Fail
        assert lhs < rhs
        out.append((p, rhs/lhs))
    return F, passing, out

ctrl = [(317, 4), (967, 1), (991, 1), (997, 1), (1033, 1), (1051, 1), (1087, 1), (1951, 1), (68311, 1),
        (173592403, 1), (88494327859513, 1), (43202142560108113, 1)]
F, P, out = analyse(ctrl)
print("control: F-157 =", F-157, "passing outputs", [geo(p, a) for i, (p, a) in enumerate(ctrl) if i in P])
print("control: min slack rhs/lhs over marked blocks = %.3e" % min(r for _, r in out if r))

# generated family: 317^4 times admissible primes, greedy towards 105/104 from below, then a last prime
random.seed(20261208)
bad = {157, 631}
n_Q = n_pass = 0; best = None; hist = {}
for trial in range(400):
    blocks = [(317, 4)]; p = 943 + random.randrange(0, 400)
    while True:
        p = nextprime(p + random.randrange(0, 60))
        if p in bad: continue
        Q = prod(b**a for b, a in blocks); sQ = prod(geo(b, a) for b, a in blocks)
        if 104*sQ*(p+1) < 105*Q*p: blocks.append((p, 1))
        else: break
    H = prod(b**a for b, a in blocks); A = 104*prod(geo(b, a) for b, a in blocks); D = 105*H - A
    top = (A - 1)//D       # F(Hq) = A - D q > 0  iff  q < A/D
    for q in [top - k for k in range(0, 4000, 1)]:
        if q <= 942 or not isprime(q) or q in bad or H % q == 0: continue
        bl = blocks + [(q, 1)]
        Qq = H*q; sQq = prod(geo(b, a) for b, a in bl)
        if gcd(Qq, sQq) != 1: continue
        F, P, out = analyse(bl)
        n_Q += 1
        if P: n_pass += 1
        hist[len(P)] = hist.get(len(P), 0) + 1
        for _, r in out:
            if r and (best is None or r < best[0]): best = (r, bl, P)
print("family: Q tested", n_Q, "with >=1 passing output", n_pass, "histogram #passing:", dict(sorted(hist.items())))
print("family: tightest slack rhs/lhs = %.3e" % best[0], "passing outputs", [geo(*best[1][i]) for i in best[2]])
print("ALL ASSERTIONS PASSED")
