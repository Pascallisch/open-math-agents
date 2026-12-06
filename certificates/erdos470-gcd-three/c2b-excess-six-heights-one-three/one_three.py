# Excess E, exactly two odd-exponent primes with heights (1, 3): N = p * q^3 * m^2, p != q odd primes not dividing the odd m.
# Both prime orders (p < q and p > q) are covered; nothing assumes which base is larger.
# s = sigma(m^2), d = 2m^2 - s > 0 (m^2 deficient: an abundant m^2 is an abundant proper divisor of N).
# sigma(N) = 2N + E  <=>  s(p+1)(q+1)(q^2+1) = (s+d) p q^3 + E
#                     <=>  p * D(q) = s(q+1)(q^2+1) - E,      D(q) = d q^3 - s(q^2+q+1)          (q-side inversion)
#                     <=>  L q^3 - W(q^2+q+1) + E = 0,       L = dp - s, W = (p+1) s           (p-side cubic)
# and, with k = dp - s, u = dq - s:  k (q^2 u - s(q+1)) = 2 m^2 s (q^2+q+1) - E d.
# Exact split at any X >= max(3, 2s/d):
#   branch A, q <= X: every prime q is tested by the q-side inversion;
#   branch B, q > X: then u >= dq/2 and s(q+1) <= dq(q+1)/2, so q^2 u - s(q+1) >= d q (q^2-q-1)/2 > 0 and
#            k < 4 m^2 s g(X) / d with g(q) = (q^2+q+1)/(q (q^2-q-1)) decreasing for q >= 3;
#            every prime p with dp - s < that bound is tested by solving the p-side cubic for an integer root q > X.
# X is chosen near (4 m^2 s / d^2)^(1/3) to balance the two branches.
import sys, time, bisect
import numpy as np
from math import isqrt
from sympy import isprime
MMAX = int(sys.argv[1]); ELIST = [int(v) for v in sys.argv[2].split(',')]; PT = int(sys.argv[3]) if len(sys.argv) > 3 else 2*10**7
MMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 1
t0 = time.time()
spf = np.zeros(MMAX+1, dtype=np.int64)
for i in range(2, isqrt(MMAX)+1):
    if spf[i] == 0:
        blk = spf[i*i::i]; blk[blk == 0] = i; spf[i*i::i] = blk
sv = np.ones(PT+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PT)+1):
    if sv[i]: sv[i*i::i] = False
primes = np.nonzero(sv)[0][1:].tolist()   # odd primes <= PT

def icbrt(n):
    if n <= 0: return 0
    x = int(round(n ** (1/3))) + 2
    while x**3 > n: x -= 1
    while (x+1)**3 <= n: x += 1
    return x

def roots_above(L, W, E, X):
    """all integers q > X with L q^3 - W (q^2+q+1) + E = 0"""
    f = lambda q: L*q**3 - W*(q*q+q+1) + E
    out = []
    if L <= 0:
        segs = [(X+1, max(X+2, isqrt(abs(E))+3), -1)]
    else:
        qc = (2*W + isqrt(4*W*W + 12*L*W))//(6*L) + 1        # f increasing on [qc, inf)
        hi = W//L + 3                                        # f(q) > 0 for q >= hi
        segs = []
        if qc > X+1: segs.append((X+1, qc, -1))              # f decreasing (or flat-start) on [X+1, qc]
        segs.append((max(X+1, qc), max(X+1, qc, hi), +1))
    for lo, hi, sg in segs:
        if lo > hi: continue
        a, b = lo, hi
        # find first q in [a, b] with sg*f(q) >= 0
        if sg*f(b) < 0: continue
        while a < b:
            mid = (a + b)//2
            if sg*f(mid) >= 0: b = mid
            else: a = mid + 1
        if f(a) == 0: out.append(a)
    return out

sols = set(); nm = 0; workA = 0; workB = 0; fallback = []
for m in range(MMIN | 1, MMAX+1, 2):
    s = 1; x = m
    while x > 1:
        p = int(spf[x]) or x; e = 0
        while x % p == 0: x //= p; e += 1
        s *= (p**(2*e+1) - 1)//(p - 1)
    M2 = m*m; d = 2*M2 - s
    if d <= 0: continue
    nm += 1
    X = max(3, -(-2*s//d), icbrt(-(-4*M2*s//(d*d))) + 1)
    Kmax = (4*M2*s*(X*X+X+1))//(d*X*(X*X-X-1)) + 1           # k = dp - s < Kmax in branch B
    pmaxB = (s + Kmax)//d + 1
    if X > PT or pmaxB > PT:
        fallback.append((m, s, d, X, pmaxB)); continue
    qa = primes[:bisect.bisect_right(primes, X)]
    pb = primes[:bisect.bisect_right(primes, pmaxB)]
    workA += len(qa); workB += len(pb)
    for E in ELIST:
        for q in qa:                                           # branch A
            if m % q == 0: continue
            D = d*q**3 - s*(q*q+q+1); num = s*(q+1)*(q*q+1) - E
            if D == 0 or num % D: continue
            pp = num//D
            if pp >= 3 and pp != q and pp % 2 and m % pp and isprime(pp): sols.add((pp*q**3*M2, pp, q, m, E))
        for pp in pb:                                          # branch B
            if m % pp == 0: continue
            L = d*pp - s
            if L >= Kmax: break
            for q in roots_above(L, (pp+1)*s, E, X):
                if q != pp and q % 2 and m % q and isprime(q): sols.add((pp*q**3*M2, pp, q, m, E))
for (N, p, q, m, E) in sols:
    from sympy import divisor_sigma
    assert int(divisor_sigma(N)) == 2*N + E, (N, p, q, m, E)
print('odd %d <= m <= %d with m^2 deficient: %d; branch A prime q tests %d; branch B prime p tests %d; table %d; fallbacks %d (%.0fs)'
      % (MMIN, MMAX, nm, workA, workB, PT, len(fallback), time.time()-t0))
for f in fallback: print('FALLBACK m=%d s=%d d=%d X=%d pmaxB=%d' % f)
for (N, p, q, m, E) in sorted(sols, key=lambda t: (t[4], t[0])): print('E=%d N=%d = %d*%d^3*%d^2  5|N=%s' % (E, N, p, q, m, N % 5 == 0))
print('E=6 solutions:', sorted(t for t in sols if t[4] == 6))
