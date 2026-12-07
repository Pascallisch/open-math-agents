# AE-C9 controls: odd primitive abundant N <= X (abundant, every N/p deficient), 3 | N.
# For each: a = v_3(N), M = N/3^a, E = sigma(N) - 2N. Test the two recorded statements
#   S1: a+1 <= tau(M);   S2(e): 3^a | sigma(M) + 2e   (at e = 2 and at the true E)
# and the E = 2 consequences
#   R1: every block p^b || N has p^b | sigma(N/p^b) + 2(p-1)   (identity p^b k = sigma(M_p)+(p-1)E at E=2)
#   R2: gcd(N, sigma(N)) = 1   (no supplier; automatic at E = 2 since gcd(N, 2N+2) = 1)
#   R3: (mod-3 parity) product of (b_q+1) over q = 1 mod 3 is 2 mod 3, all q = 2 mod 3 at even b
import sys, numpy as np
from math import gcd
from sympy import factorint
X = int(sys.argv[1])
sig = np.ones(X + 1, dtype=np.int64)
for d in range(2, X + 1):
    sig[d::d] += d
def sg(n): return int(sig[n])
def tau(f):
    t = 1
    for e in f.values(): t *= e + 1
    return t
cnt = {'prim3': 0, 'S1': 0, 'S1S2_2': 0, 'S1S2_true': 0}
rows = []
for N in range(3, X + 1, 6):           # odd multiples of 3
    s = sg(N)
    if s <= 2 * N: continue
    f = factorint(N)
    if any(sg(N // p) >= 2 * (N // p) for p in f): continue
    cnt['prim3'] += 1
    a = f[3]; M = N // 3**a; fM = {p: e for p, e in f.items() if p != 3}
    E = s - 2 * N
    s1 = a + 1 <= tau(fM)
    s2_2 = (sg(M) + 4) % 3**a == 0
    s2_t = (sg(M) + 2 * E) % 3**a == 0
    cnt['S1'] += s1; cnt['S1S2_2'] += s1 and s2_2; cnt['S1S2_true'] += s1 and s2_t
    if s1 and s2_2:
        r1 = all((sg(N // p**b) + 2 * (p - 1)) % p**b == 0 for p, b in f.items())
        r2 = gcd(N, s) == 1
        prod = 1; even2 = True
        for q, b in fM.items():
            if q % 3 == 1: prod *= b + 1
            elif b % 2: even2 = False
        r3 = prod % 3 == 2 and even2
        blk = {p: (sg(N // p**b) + 2 * (p - 1)) % p**b == 0 for p, b in f.items()}
        vex = {p: True for p in f}   # exact valuation check v_p(sigma(M_p)+(p-1)E) == b at the true E
        for p, b in f.items():
            t = sg(N // p**b) + (p - 1) * E; v = 0
            while t % p == 0: t //= p; v += 1
            vex[p] = (v == b)
        rows.append((N, dict(f), E, r1, r2, r3, blk, all(vex.values())))
print("X", X, cnt)
from collections import Counter
pat = Counter()
for N, f, E, r1, r2, r3, blk, vx in rows:
    miss = [p for p in f if p != 3 and not blk[p]]
    pat[len(miss)] += 1
    if len(rows) <= 60 or len(miss) <= 1 or (r2 and len(miss) <= 2):
        print(N, f, "E=%d" % E, "R2" if r2 else "notR2", "R3" if r3 else "notR3", "other blocks failing:", miss, "exactval" if vx else "VALFAIL")
print("rows with S1 and S2(2):", len(rows), "by number of failing other blocks:", dict(sorted(pat.items())))
print("no-supplier rows:", sum(1 for r in rows if r[4]), " R3 rows:", sum(1 for r in rows if r[5]), " exact-valuation identity holds in all:", all(r[7] for r in rows))
