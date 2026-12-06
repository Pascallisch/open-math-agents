# Least odd N with sigma(N) > 2N (times KAPPA) satisfying the excess-six residue rules when 3 and 5 do not divide N,
# for ANY number of odd-exponent primes.  Rules (C46 ledger, sigma(N) = 2(N+3), 3 does not divide N+3):
#   l = 2 (mod 3): exponent even;  l = 1 (mod 3): exponent a != 2 (mod 3);
#   #{ l = 1 (mod 3) : a = 1 (mod 3) } is odd.
# Leaf filters (necessary, exact at the leaf): the 2-adic ledger sum_{a odd} [v2(l+1)+v2(a+1)-1] = v2(N+3)+1,
# and the t-ledger v_t(sigma(N)) = v_t(N+3) for t in TL (default 7, 11, 13; 5 always: 5 does not divide N).
# Exhaustive branch-and-bound over primes 7 <= l < PMAX (l != 5) with all exponents; pruning uses the valid bound that
# k extra primes with product <= room raise the index by at most the factor of the k smallest remaining primes.
import sys
from fractions import Fraction as F
from sympy import primerange
B = int(sys.argv[1]); KAPPA = F(sys.argv[2]) if len(sys.argv) > 2 else F(1)
PMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 10**5
TL = [5, 7, 11, 13]
NOPAR = len(sys.argv) > 4
PR = [l for l in primerange(7, PMAX)]
THR = 2*KAPPA
def v(t, n):
    c = 0
    while n % t == 0: n //= t; c += 1
    return c
def ub_rest(i, room):
    u = 1.0; prod = 1
    for l in PR[i:]:
        if prod * l > room: break
        prod *= l; u *= l/(l-1)
    return u
cand = []; leaf_ok = []
def dfs(i, N, sig, par, fac):
    I = F(sig, N)
    if I > THR and (par % 2 == 1 or NOPAR):
        cand.append(N)
        # leaf filters
        oddp = [(l, a) for l, a in fac if a % 2]
        s2 = sum(v(2, l+1) + v(2, a+1) - 1 for l, a in oddp)
        ok2 = (s2 == v(2, N+3) + 1)
        okt = all(v(t, sig) == v(t, N+3) for t in TL)
        if ok2 and okt: leaf_ok.append((N, float(I), list(fac)))
    if float(I) * ub_rest(i, B // N) * (1 + 1e-12) <= float(THR): return
    for k in range(i, len(PR)):
        l = PR[k]
        if N * l > B: break
        if float(I) * ub_rest(k, B // N) * (1 + 1e-12) <= float(THR): break
        a = 0; pw = 1; sp = 1
        while True:
            a += 1; pw *= l; sp += pw
            if N * pw > B: break
            if l % 3 == 2 and a % 2: continue
            if l % 3 == 1 and a % 3 == 2: continue
            dfs(k+1, N*pw, sig*sp, par + (1 if (l % 3 == 1 and a % 3 == 1) else 0), fac + [(l, a)])
dfs(0, 1, 1, 0, [])
cand.sort(); leaf_ok.sort()
print('KAPPA %s, N <= %d, primes < %d: candidates with index > 2*KAPPA and parity rule: %d; also passing 2-adic and t-ledgers %s: %d'
      % (KAPPA, B, PMAX, len(cand), TL, len(leaf_ok)))
print('least candidate:', cand[:1])
for t in leaf_ok[:5]: print('leaf-ok', t)
