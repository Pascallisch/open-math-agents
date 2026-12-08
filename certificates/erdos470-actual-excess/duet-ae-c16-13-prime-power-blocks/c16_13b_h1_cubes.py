"""C16.13b: close H1 for every last block p^a' with sigma(p^(a'-1)) <= sigma(p*^2) (all cubes p^3, p <= p*).

Same reduction as c16_13_prime_power_pb.py (identity (I'), residue s = (G Lambda z + 157)(105H)^(-1) mod D, s < D).
The ~1e8 residue survivors are listed output-sensitively with a Gauss-reduced lattice (latt.py, checked against the
floor-sum bisection), and each per-pattern total is cross-checked against the exact floor-sum count.  Each survivor s
is tested for s = sigma(p^(a'-1)) with a' >= 2 and p <= p*: a' = 2 by s - 1 <= p*, a' = 3 by an exact integer
square root of 4s - 3, a' = 4, 5 by float roots with neighbours checked exactly, a' >= 6 by a precomputed set.
"""
import sys, time
from math import prod, gcd, lcm, isqrt
from itertools import combinations
from multiprocessing import Pool
sys.path.insert(0, '.')
from fs import count_in
from latt import enum
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
bl = H1
H = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sH = prod(S); D = 105*H - 104*sH
assert D > 0 and gcd(H, sH) == 1 and gcd(sH, 105*157) == 1 and gcd(105*H, D) == 1
PSTAR = (105*H - 1)//D
SMAX = geo(PSTAR, 2); assert SMAX < D
INV = pow(105*H % D, -1, D)
best_O = {}
for k in range(1, len(S) + 1):
    for sub in combinations(S, k):
        L = lcm(*sub); O = prod(sub)//L
        if O > best_O.get(L, 0): best_O[L] = O
LO = [(L, O) for L, O in best_O.items() if O >= 2]
ext = [p for p, a in bl if p != 317]
Gs = [prod(sub) * 317**c for k in range(len(ext) + 1) for sub in combinations(ext, k) for c in range(5)]
HIGH = {}
for a in range(6, 200):
    if 2**(a-1) > SMAX: break
    p = 2
    while geo(p, a-1) <= SMAX:
        HIGH.setdefault(geo(p, a-1), []).append((p, a)); p += 1
def reps(s):
    out = []
    if s - 1 <= PSTAR: out.append((s - 1, 2))
    t = 4*s - 3; r = isqrt(t)
    if r*r == t and (r - 1) % 2 == 0 and 2 <= (r - 1)//2 <= PSTAR: out.append(((r - 1)//2, 3))
    for a in (4, 5):
        p0 = int(round(float(s) ** (1.0/(a-1))))
        for p in (p0 - 1, p0, p0 + 1):
            if p >= 2 and geo(p, a-1) == s: out.append((p, a))
    out += HIGH.get(s, [])
    return out
def work(G):
    n = 0; hits = []
    for L, O in LO:
        GL = G*L; A = GL*INV % D; B = (GL + 157)*INV % D
        c = 0
        for i, s in enum(O - 1, D, A, B, 3, SMAX):
            c += 1
            for p, a in reps(s): hits.append((s, p, a, G, L, i + 1))
        assert c == count_in(O - 1, D, A, B, 3, SMAX), (G, L)
        n += c
    return n, hits
if __name__ == "__main__":
    t0 = time.time()
    print("H1, all s <= sigma(p*^2): D = %.3e, p* = %d, s_max = %.3e; |HIGH| = %d" % (D, PSTAR, SMAX, len(HIGH)))
    print("  patterns: |G| %d x |Lambda with O>=2| %d = %d" % (len(Gs), len(LO), len(Gs)*len(LO))); sys.stdout.flush()
    total = 0; hits = []; done = 0
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for n, h in pool.imap_unordered(work, Gs, chunksize=2):
            total += n; hits += h; done += 1
            if done % 256 == 0: print("  ... %d/%d G done, survivors so far %d, %.0f s" % (done, len(Gs), total, time.time() - t0)); sys.stdout.flush()
    print("  residue survivors (z < O with s in [3, s_max]), each pattern cross-checked against the floor-sum count: %d" % total)
    print("  survivors that are geometric sums sigma(p^(a'-1)), a' >= 2, p <= p*: %d" % len(hits))
    nfail = 0; worst = None
    for s, p, a, G0, L0, z in sorted(set(hits)):
        Fm = geo(p, a-1)*(105*H - D*p) - (D + 157)
        if Fm <= 0: print("  hit p=%d a'=%d has F <= 157" % (p, a)); continue
        G = gcd(H, Fm); passing = [x for x in S if Fm % x == 0]
        margin = Fm / (G*prod(passing))
        print("  hit: p=%d a'=%d (from G=%d, z=%d): actual G=%d, passing %d, exact margin %.3e" % (p, a, G0, z, G, len(passing), margin))
        if margin < 1: nfail += 1
    print("  RESULT: (PB) holds on H1 for every last block p^a' with sigma(p^(a'-1)) <= sigma(p*^2) (all p^2, p^3 with p <= p*): %s" % (nfail == 0))
    print("  time %.0f s" % (time.time() - t0))
