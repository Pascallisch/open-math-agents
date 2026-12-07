# AE-C1 (Claude Duet): optional-631 branch of 104 sigma(Q) = 105 Q + 157, Q = T*317^e*631^f, primes of T > 942.
# For fixed (e,f) the equation forces 105*T*u*v + 157 == 0 (mod 104*sigma(u)*sigma(v)), so T lies in ONE class
# T0(e,f) mod M = 104 sigma(u) sigma(v), and sigma(T) is then forced: s(T) = (105 T u v + 157)/M.
# We test every T = T0 + j*M, 0 <= j < J, and reject exactly by:
#   small : a prime <= 941 divides T
#   sigF  : sigma of the part of T built from primes in (941, B] does not divide the forced s(T)
#   abund : rough cofactor R (all primes > B) would need sigma(R)/R = sR/R >= ((B+1)/B)^w, w = max k with (B+1)^k <= R,
#           or sR <= R, or (R < (B+1)^2, so R prime) sR != R+1
# Survivors are printed as UNRESOLVED; an exact equality prints HIT.
import sys, math
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpz
from sympy import primerange

B = int(sys.argv[1]); J = int(sys.argv[2]); EMAX = int(sys.argv[3]); FMAX = int(sys.argv[4])
import os
sys.set_int_max_str_digits(0)
B2 = int(os.environ.get('B2', '0'))   # optional second-stage bound (0 = off)
P941 = mpz(1)
for p in primerange(2, 942): P941 *= p
# product tree over the primes in (941, B]: the top node is PB; split a gcd down the tree to list its primes
def make_tree(bound):
    lev = [[mpz(p) for p in primerange(942, bound + 1)]]
    while len(lev[-1]) > 1:
        L0 = lev[-1]
        lev.append([L0[i] * L0[i + 1] if i + 1 < len(L0) else L0[i] for i in range(0, len(L0), 2)])
    return lev
TREES = {B: make_tree(B)}
if B2 > B: TREES[B2] = make_tree(B2)
LEV = TREES[B]; PB = LEV[-1][0]

def primes_of(g, LEV, lev=None, idx=0):
    # primes p in (941, B] dividing g (g | PB), found by gcds down the product tree
    if lev is None: lev = len(LEV) - 1
    if lev == 0: return [LEV[0][idx]]
    res = []
    for c in (2*idx, 2*idx + 1):
        if c < len(LEV[lev - 1]):
            h = gmpy2.gcd(g, LEV[lev - 1][c])
            if h > 1: res += primes_of(h, LEV, lev - 1, c)
    return res

def sig_pp(p, a): return (p**(a + 1) - 1) // (p - 1)


def classify(T, s):
    """exact rejection test for: T > 1, all primes of T > 941, sigma(T) == s. Returns (tag, F, R).
    Stage 1 uses primes up to B; a candidate left unresolved is retried with primes up to B2 (if B2 > B)."""
    if T <= 1:
        return ('HIT' if (T == 1 and s == 1) else 'nonpos', 0, 0)
    if gmpy2.gcd(T, P941) != 1: return ('small', 0, 0)
    res = None
    for bound in sorted(TREES):
        res = classify_at(T, s, bound, TREES[bound])
        if res[0] != 'UNRESOLVED': return res
    return res

def classify_at(T, s, bound, LEV):
    g = gmpy2.gcd(T, LEV[-1][0])
    F = mpz(1); sF = mpz(1)
    if g > 1:
        for p in primes_of(g, LEV):
            k = 0; q = mpz(p); TT = T
            while TT % q == 0: TT //= q; k += 1
            F *= q**k; sF *= sig_pp(q, k)
    if s % sF: return ('sigF', F, 0)
    R = T // F; sR = s // sF
    if R == 1: return ('HIT' if sR == 1 else 'sigF', F, R)
    if sR <= R: return ('abund', F, R)
    if R < (bound + 1)**2: return ('HIT' if sR == R + 1 else 'abund', F, R)
    w = 0; t = mpz(bound + 1)
    while t <= R: w += 1; t *= (bound + 1)
    if sR * mpz(bound)**w >= R * mpz(bound + 1)**w: return ('abund', F, R)
    return ('UNRESOLVED', F, R)

def admissible(e, f):
    return e % 2 == 0 and e % 3 != 2 and math.gcd(f + 1, 105) == 1 and f % 316 != 315

def run(ef):
    e, f = ef
    u = mpz(317)**e; v = mpz(631)**f
    su = (317*u - 1)//316; sv = (631*v - 1)//630
    M = 104*su*sv
    a = (105*u*v) % M
    assert gmpy2.gcd(a, M) == 1
    T0 = (-157 * gmpy2.invert(a, M)) % M
    assert (105*T0*u*v + 157) % M == 0
    s = (105*T0*u*v + 157)//M; ds = 105*u*v
    T = T0
    cnt = dict(small=0, sigF=0, abund=0, unres=0, hit=0, nonpos=0)
    out = []
    for j in range(J):
        if j:
            T += M; s += ds
        tag, F, R = classify(T, s)
        key = {'HIT': 'hit', 'UNRESOLVED': 'unres'}.get(tag, tag)
        cnt[key] += 1
        if tag == 'HIT': out.append(('HIT', e, f, j, int(T), int(s)))
        elif tag == 'UNRESOLVED': out.append(('UNRESOLVED', e, f, j, 'digitsT=%d' % T.num_digits(10), 'F=%d' % F, 'digitsR=%d' % R.num_digits(10)))
    return (e, f, int(M), int(T0), cnt, out)

if __name__ == '__main__':
    pairs = [(e, f) for e in range(2, EMAX + 1) for f in range(1, FMAX + 1) if admissible(e, f)]
    if len(sys.argv) > 5:   # optional explicit pair list "e:f,e:f,..." (each must be admissible)
        pairs = [tuple(map(int, x.split(':'))) for x in sys.argv[5].split(',')]
        assert all(admissible(e, f) for e, f in pairs)
    print(f'# B={B} B2={B2} J={J} EMAX={EMAX} FMAX={FMAX} pairs={len(pairs)}', flush=True)
    tot = dict(small=0, sigF=0, abund=0, unres=0, hit=0, nonpos=0)
    with Pool(4) as pool:
        for e, f, M, T0, cnt, out in pool.imap(run, pairs):
            for k in tot: tot[k] += cnt[k]
            print(f'e={e} f={f} log10M={math.log10(M):.2f} log10(J*M)={math.log10(J*M):.2f} ' + ' '.join(f'{k}={cnt[k]}' for k in cnt), flush=True)
            for o in out: print(*o, flush=True)
    print('# TOTAL', ' '.join(f'{k}={tot[k]}' for k in tot), 'candidates=', J*len(pairs))
