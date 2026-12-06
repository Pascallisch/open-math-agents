# Output-side search: for prime length m, primes l1<l2 with l_i = 1 mod 2m, 313 < l_i <= L, exponents a,b>=1,
# l1^a l2^b <= NMAX: is l1^a l2^b = R_m(p) for a prime p? Then group solutions by pair {l1,l2}.
# Complements the base-side scans: covers every base p with R_m(p) <= NMAX whose two outputs are <= L.
import sys, time
from math import isqrt
from sympy import primerange, isprime, integer_nthroot
from collections import defaultdict
def R(p, m): return (p**m - 1)//(p - 1)
def run(m, L, NMAX):
    t0 = time.time()
    P = [l for l in primerange(314, L+1) if l % (2*m) == 1]
    pw = {l: [] for l in P}
    for l in P:
        v = l
        while v <= NMAX // P[0]:
            pw[l].append(v); v *= l
    hits = defaultdict(list); checks = 0
    for i, l1 in enumerate(P):
        for l2 in P[i+1:]:
            if l1*l2 > NMAX: break
            for x in pw[l1]:
                if x*l2 > NMAX: break
                for y in pw[l2]:
                    N = x*y
                    if N > NMAX: break
                    checks += 1
                    if m == 3:
                        d = 4*N - 3; s = isqrt(d)
                        if s*s != d: continue
                        p = (s - 1)//2
                        cand = [p]
                    else:
                        r = integer_nthroot(N, m-1)[0]; cand = [r, r-1]
                    for p in cand:
                        if p > 1 and R(p, m) == N and isprime(p):
                            hits[(l1, l2)].append((p, x, y))
    multi = {k: v for k, v in hits.items() if len(v) > 1}
    print('m=%d L=%d NMAX=1e%d: %d output primes, %d products checked, %d dual blocks found, pairs with >=2 blocks: %s (%.0fs)'
          % (m, L, len(str(NMAX))-1, len(P), checks, sum(len(v) for v in hits.values()), multi, time.time()-t0), flush=True)
    for k, v in sorted(hits.items()):
        for (p, x, y) in v:
            if x not in (k[0],) or y not in (k[1],):
                print('  non-(1,1) block:', m, p, k, x, y, flush=True)

run(3, 5*10**4, 10**80)
run(5, 5*10**4, 10**80)
run(7, 5*10**4, 10**80)
run(11, 3*10**4, 10**80)
run(13, 3*10**4, 10**80)
run(17, 2*10**4, 10**80)
run(19, 2*10**4, 10**80)
