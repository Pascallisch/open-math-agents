# Minimal two-output controls and literal semiperfection certificates (excess as a sum of distinct proper divisors).
from sympy import factorint, divisors, isprime
from itertools import combinations
R = lambda p, m: (p**m - 1)//(p - 1)
def sig(n):
    s = 1
    for p, e in factorint(n).items(): s *= R(p, e + 1)
    return s
def odd_part(s):
    while s % 2 == 0: s //= 2
    return s
def cert(N):
    E = sig(N) - 2*N; ds = [d for d in divisors(N) if d < N][::-1]
    # greedy with suffix sums and bounded backtracking
    suf = [0]*(len(ds)+1)
    for i in range(len(ds)-1, -1, -1): suf[i] = suf[i+1] + ds[i]
    import sys; sys.setrecursionlimit(10000); steps = [0]
    def go(i, r, acc):
        steps[0] += 1
        if r == 0: return acc
        if i == len(ds) or suf[i] < r or steps[0] > 10**6: return None
        if ds[i] <= r:
            got = go(i+1, r - ds[i], acc + [ds[i]])
            if got is not None: return got
        return go(i+1, r, acc)
    return E, go(0, E, [])
blocks = [(3,7),(5,7),(7,5),(3,13),(5,11)]
for (p1,m1),(p2,m2) in [((3,7),(5,7)),((5,7),(7,5)),((3,13),(5,7)),((3,7),(5,11))]:
    core = p1**(m1-1)*p2**(m2-1)
    pool = [q for q in (3,7,31,127,8191) if q not in (p1,p2)]
    best = None
    for r in range(len(pool)+1):
        for S in combinations(pool, r):
            N = core
            for q in S: N *= q
            if sig(N) > 2*N and best is None: best = N
        if best: break
    N = best; o = factorint(odd_part(sig(N)))
    E, c = cert(N)
    ok = c is not None and sum(c) == E and len(set(c)) == len(c) and all(N % d == 0 and d < N for d in c)
    print('N=%d = %s  odd outputs %s  I=%.5f  excess %d  semiperfect certificate: %s (%d terms)' % (N, factorint(N), sorted(o), sig(N)/N, E, ok, len(c) if c else -1))
