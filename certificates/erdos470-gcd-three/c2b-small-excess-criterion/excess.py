# Exact small-excess criterion. N odd, sigma(N) = 2N + E with 0 < E < N. N is semiperfect iff some set S of distinct
# divisors of N sums to E (complement then sums to 2N and contains N, as all divisors other than N are < N... and
# S cannot contain N since N > E). Every element of S is an odd number <= E, and S consists of divisors of N iff lcm(S) | N.
# So: N weird  <=>  no element of L_E divides N, where L_E = minimal (under divisibility) lcm(S) over sets S of
# distinct odd numbers summing to E. (|S| is even iff E is even.)
import sys, time
from math import lcm
def L(E):
    res = set()
    def dfs(start, rem, cur):
        if rem == 0:
            res.add(cur); return
        d = start
        while d <= rem:
            nl = lcm(cur, d)
            if nl <= 10**30: dfs(d + 2, rem - d, nl)
            d += 2
    dfs(1, E, 1)
    m = sorted(res)
    mins = []
    for x in m:
        if not any(x % y == 0 for y in mins): mins.append(x)
    return mins
t0 = time.time()
for E in range(1, int(sys.argv[1]) + 1):
    mins = L(E)
    print(E, len(mins), ' '.join(map(str, mins[:12])) + (' ...' if len(mins) > 12 else ''), flush=True)
print('time %.0fs' % (time.time() - t0))
