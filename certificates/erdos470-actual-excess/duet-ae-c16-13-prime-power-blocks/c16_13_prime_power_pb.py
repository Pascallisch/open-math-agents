"""C16.13: the overlap-free budget (PB) for a prime-power last block p^a, a >= 2, on the recorded prefixes H1-H3.

Setting (C16.10): prefix H deficient, gcd(H, sigma(H)) = gcd(sigma(H), 105) = 1, D = 105H - 104 sigma(H) > 0,
Q = H p^a, F = 104 sigma(Q) - 105Q, s = sigma(p^(a-1)).  Identity (I) factors as
    F - 157 = s * (105H - D p) - (D + 157).                                            (I')
A passing output forces F > 157, hence 105H - D p > 0, i.e. p <= p* = floor((105H - 1)/D), so s <= sigma(p*^(a-1)).
With G = gcd(H, F - 157), Lambda = lcm(passing outputs of H), Z' = (F - 157)/(G Lambda), O = prod/lcm:
    (PB) G * prod(passing) <= F - 157   <=>   Z' >= O.
G Lambda is prime to D, and (I') gives G Lambda Z' = 105 H s - 157 (mod D), so if (PB) fails with Z' = z in [1, O):
    s = (G Lambda z + 157) * (105H)^(-1)  (mod D).
When s_max := sigma(p*^(a-1)) < D, s equals that residue.  So: for every (G, Lambda) [G any divisor of H built from
whole exterior blocks and 317^c, c <= 4; Lambda any lcm of a set of outputs, O its largest overlap], count the z in
[1, O) whose residue lies in [3, s_max] (exact floor-sum count).  Every surviving s is listed and every
representation s = sigma(p^(a'-1)), a' >= 2, p <= p*, is checked exactly.  p is not assumed prime.
Usage: python3 c16_13_prime_power_pb.py PREFIX A [workers] [s_cap]  (s_cap: check only s <= s_cap; partial coverage)
"""
import sys, time
from math import prod, gcd, lcm, isqrt
from itertools import combinations
from multiprocessing import Pool
sys.path.insert(0, '.')
from fs import count_in, list_in
def geo(p, a): return (p**(a+1) - 1)//(p - 1)
H1 = [(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
PREF = {"H1": H1, "H2": H1 + [(88494327859513,1)], "H3": H1 + [(88494327859513,1),(100088415977033527,1)]}
name, A_EXP = sys.argv[1], int(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 4
bl = PREF[name]
H = prod(p**a for p, a in bl); S = [geo(p, a) for p, a in bl]; sH = prod(S); D = 105*H - 104*sH
assert D > 0 and gcd(H, sH) == 1 and gcd(sH, 105*157) == 1 and gcd(105*H, D) == 1
PSTAR = (105*H - 1)//D
assert 105*H - D*PSTAR > 0 and 105*H - D*(PSTAR + 1) <= 0
SMAX = geo(PSTAR, A_EXP - 1)
if len(sys.argv) > 4: SMAX = min(SMAX, int(sys.argv[4]))   # partial coverage: s <= cap only
assert SMAX < D, "s_max >= D: residue does not determine s"
INV = pow(105*H % D, -1, D)
best_O = {}
for k in range(1, len(S) + 1):
    for sub in combinations(S, k):
        L = lcm(*sub); O = prod(sub)//L
        if O > best_O.get(L, 0): best_O[L] = O
LO = [(L, O) for L, O in best_O.items() if O >= 2]       # O = 1 cannot fail (PB is then Lemma V)
ext = [p for p, a in bl if p != 317]
Gs = [prod(sub) * 317**c for k in range(len(ext) + 1) for sub in combinations(ext, k) for c in range(5)]
def work(G):
    n = 0; cands = []
    for L, O in LO:
        GL = G*L; Acoef = GL*INV % D; Bcoef = (GL + 157)*INV % D
        n += 1
        if count_in(O - 1, D, Acoef, Bcoef, 3, SMAX):
            for i in list_in(O - 1, D, Acoef, Bcoef, 3, SMAX):
                cands.append(((GL*(i+1) + 157)*INV % D, G, L, i + 1))
    return n, cands
def iroot(n, k):
    """floor(n^(1/k)) for n >= 0, k >= 1."""
    if k == 1 or n < 2: return n
    x = int(round(n ** (1.0/k))) if n < 2**1000 else 1 << ((n.bit_length() + k - 1)//k)
    x = max(x, 1)
    while x**k > n: x -= 1
    while (x+1)**k <= n: x += 1
    return x
def reps(s):
    """All (p, a) with a >= 2, p >= 2, sigma(p^(a-1)) = s (geometric sum), p <= PSTAR.
    geo(p, a-1) = s forces p^(a-1) < s < (p+1)^(a-1), so p = floor((s-1)^(1/(a-1))) is the only candidate."""
    out = []
    for a in range(2, 200):
        if 2**(a-1) > s: break
        p = iroot(s - 1, a - 1)
        for q in (p - 1, p):
            if 2 <= q <= PSTAR and geo(q, a-1) == s: out.append((q, a))
    return out
def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for b in (2,3,5,7,11,13,17,19,23,29,31,37):   # deterministic below 3.3e24
        x = pow(b, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
if __name__ == "__main__":
    t0 = time.time()
    # (I') sanity on a few blocks
    for p in (947, 953, 10007):
        for a in (1, 2, 3, 4):
            F = 104*sH*geo(p, a) - 105*H*p**a
            assert F - 157 == geo(p, a-1)*(105*H - D*p) - (D + 157)
    print("%s, a = %d: D = %.3e, p* = %d (%.3e), s_max = %.3e (s_max/D = %.2e)" % (name, A_EXP, D, PSTAR, PSTAR, SMAX, SMAX/D))
    print("  patterns: |G| %d x |Lambda with O>=2| %d = %d" % (len(Gs), len(LO), len(Gs)*len(LO)))
    sys.stdout.flush()
    total = 0; allc = []
    with Pool(W) as pool:
        for n, c in pool.imap_unordered(work, Gs, chunksize=4):
            total += n; allc += c
    print("  pairs scanned %d; residue survivors (z < O with s in [3, s_max]): %d" % (total, len(allc)))
    ss = sorted(set(c[0] for c in allc))
    print("  distinct survivor values s: %d" % len(ss))
    nrep = nreal = nfail = 0; worst = None
    for s in ss:
        for p, a in reps(s):
            nrep += 1
            Fm = geo(p, a-1)*(105*H - D*p) - (D + 157)
            if Fm <= 0: continue
            G = gcd(H, Fm); passing = [x for x in S if Fm % x == 0]
            margin = Fm / (G*prod(passing))
            real = is_prime(p) and p > 942 and H % p and gcd(geo(p, a), 105*157*H) == 1 if p < 3*10**24 else None
            nreal += bool(real)
            if margin < 1: nfail += 1; print("  PB FAILS: p=%d a=%d real=%s margin=%.3e" % (p, a, real, margin))
            if worst is None or margin < worst[0]: worst = (margin, p, a, real)
    print("  representations s = sigma(p^(a'-1)) with p <= p*: %d (realizable R372 last blocks among them: %d); PB failures: %d"
          % (nrep, nreal, nfail))
    if worst: print("  smallest exact margin (F-157)/(G prod passing) among them: %.3e at p=%d, a'=%d" % worst[:3])
    print("  RESULT: (PB) holds for every last block p^a', a' >= 2, with sigma(p^(a'-1)) <= s_max, on %s: %s"
          % (name, nfail == 0))
    print("  time %.0f s" % (time.time() - t0))
