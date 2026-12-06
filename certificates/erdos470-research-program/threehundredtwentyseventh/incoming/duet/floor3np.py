# Core floor for E = 6, three singletons p<q<r, class N = 1 (mod 8), 5 not dividing N, 3 not dividing N (sub-case (a)).
# Ledger facts used (proved in README):
#   p, q, r = 1 (mod 12)  =>  prod (1+1/p_i) <= (14/13)(38/37)(62/61), so I(m^2) > 2 * 13*37*61 / (14*38*62) =: J;
#   m coprime to 2, 3, 5;  every prime l = 1 (mod 3) dividing m has exponent e with e != 1 (mod 3);
#   the number of primes l = 1 (mod 3) in m with e = 2 (mod 3) is even;  I(m^2) < 2 (deficient core).
# Finds the least m (by exact search: exhaustive branch-and-bound over prime-power choices, bound B) with J < I(m^2) < 2.
import sys
from fractions import Fraction as F
from sympy import primerange
import sys
NOPAR = len(sys.argv) > 3
KAPPA = F(sys.argv[2]) if len(sys.argv) > 2 else F(1)   # test scaling of the thresholds (1 for the real run)
J = F(2*13*37*73, 14*38*74) * KAPPA   # pqr = 1 (mod 8): two primes = 13 (mod 24) and one = 1 (mod 24) at best
PR = [l for l in primerange(7, 10**5) if l != 5]
def Ipow(l, e): return F(l**(2*e+1) - 1, (l - 1) * l**(2*e))
def allowed(l):   # every exponent (the loop stops once l^e exceeds the bound); e = 1 (mod 3) is excluded for l = 1 (mod 3)
    return [e for e in range(1, 200) if l % 3 == 2 or e % 3 != 1]
best = [None]
S12 = [t for t in primerange(13, 10**4) if t % 12 == 1]
S13 = [t for t in S12 if t % 8 == 5]; S1 = [t for t in S12 if t % 8 == 1]
def Jof(m):   # 2 / max prod(1+1/p) over admissible singleton triples coprime to m: p,q,r = 1 (12) and pqr = 1 (8)
    a = [t for t in S13 if m % t][:2]; b = [t for t in S1 if m % t][:3]
    best = max(F((a[0]+1)*(a[1]+1)*(b[0]+1), a[0]*a[1]*b[0]), F((b[0]+1)*(b[1]+1)*(b[2]+1), b[0]*b[1]*b[2]))
    return 2 / best * KAPPA
def ub_rest(i, room):   # upper bound on the extra index from primes PR[i:] with product <= room:
    # a subset of k primes with product <= room has its index factor at most that of the k smallest, whose product is <= room
    u = 1.0; prod = 1
    for l in PR[i:]:
        if prod * l > room: break          # relaxation: every remaining prime may enter at cost l (exponent 1)
        prod *= l; u *= l/(l-1)
    return u
def dfs(i, m, I, par, B, out):
    if I > J and I < 2 and (par % 2 == 0 or NOPAR):
        Jm = Jof(m)
        if I > Jm: out.append((m, I, True))
    if I >= 2: return
    Jn = float(Jof(m))
    if float(I) * ub_rest(i, B // m) * (1 + 1e-12) <= Jn: return
    for k in range(i, len(PR)):
        l = PR[k]
        if m * l > B: break
        mn = l if l % 3 == 2 else l*l
        if m * mn > B: continue
        if float(I) * ub_rest(k, B // m) * (1 + 1e-12) <= Jn: break
        for e in allowed(l):
            if m * l**e > B: break
            dfs(k+1, m * l**e, I * Ipow(l, e), par + (1 if (l % 3 == 1 and e % 3 == 2) else 0), B, out)
B = int(sys.argv[1])
out = []
dfs(0, 1, F(1), 0, B, out)
out.sort()
ref = [t for t in out if t[2]]
print('J = %s ~ %.6f; admissible cores m <= %d: %d; also above the refined threshold (singletons coprime to m): %d' % (J, float(J), B, len(out), len(ref)))
for m, I, ok in out[:6]: print('base', m, float(I), dict(__import__('sympy').factorint(m)))
for m, I, ok in ref[:6]: print('refined', m, float(I), dict(__import__('sympy').factorint(m)))
