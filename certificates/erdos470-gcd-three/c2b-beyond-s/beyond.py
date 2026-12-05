# Beyond-s digit classes. H odd deficient, P=P(H) proper-divisor subset sums, s=sigma-H, M=sigma(H),
# Y = P ∪ (H+P). For fresh prime q with s < q < H, digit c in [0,q-1] has options
# J(c) = {j : c + j q in Y}. Claimed rules (with mu = M-2q, alpha = H-q, Z = low holes, holes of P = Z ∪ (s-Z)):
#   j=0 iff c in P;  j=1 iff c>=alpha and c-alpha in P;  j=2 iff c<=mu and c+2q-H in P;  j>=3 never.
# Theorem (band s < q <= min(H, (M+1)/2) - 2F... checked as: mu >= 2F and alpha >= 2F):
#   K0 = (mu - Z) ∪ (mu, alpha) ∪ (alpha + Z),  K1 = (s - Z) ∪ (s, q),  K2 = Z,  no empty J.
# Near M/2 (mu < max Z): residues z in Z with mu < z < alpha have J empty, so every x = z mod q is missing.
import sys
from sympy import divisors, primerange
def Pbits(n):
    b = 1
    for d in divisors(n)[:-1]: b |= b << d
    return b
NMAX = int(sys.argv[1]); cores = tests = bad = cat = 0
for H in range(3, NMAX, 2):
    ds = divisors(H); M = sum(ds); s = M - H; D = H - s
    if D <= 0: continue
    b = Pbits(H); inP = lambda x: 0 <= x <= s and (b >> x) & 1
    hs = [x for x in range(s + 1) if not inP(x)]
    Z = [h for h in hs if h <= s // 2]
    if any(y - x < 3 for x, y in zip(hs, hs[1:])): continue
    F = max(Z) + 1 if Z else 0
    if s - 2 * F < 0 or s < 20: continue
    Ys = set(x for x in range(s + 1) if inP(x)) | set(H + x for x in range(s + 1) if inP(x))
    cores += 1
    for q in primerange(max(s + 1, 3), H):
        if H % q == 0: continue
        mu, al = M - 2 * q, H - q
        J = {c: {j for j in range(4) if c + j * q in Ys} for c in range(q)}
        if mu >= 2 * F and al >= 2 * F:
            Zs = set(Z)
            K0 = {mu - z for z in Z} | set(range(mu + 1, al)) | {al + z for z in Z}
            K1 = {s - z for z in Z} | set(range(s + 1, q))
            K2 = Zs
            tests += 1
            got = {j: {c for c in J if J[c] == {j}} for j in range(3)}
            empty = [c for c in J if not J[c]]
            if got[0] != K0 or got[1] != K1 or got[2] != K2 or empty:
                bad += 1
                if bad < 6: print("FAIL", H, q, F, Z, empty[:5])
        else:
            empty = [c for c in J if not J[c]]
            if empty: cat += 1
            if empty and cat <= 3: print("outside band, empty digit classes:", H, q, "mu", mu, "alpha", al, empty[:8])
print("cores", cores, "band tests", tests, "failures", bad, "outside-band primes with empty digit classes", cat)
