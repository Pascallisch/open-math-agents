# Exact search: all odd N <= B with sigma(N) = 2N + E, 3 | N, 5 not dividing N (E <= 10).
# DFS over prime powers in increasing prime order, 3^a first.  A node P (a unitary divisor of N) is cut when
#   sigma(P) - 2P > 0 and != E   (unitary extensions x: excess >= E' x + sigma(P) > E),
#   or I(P) * (best index factor reachable within B/P) <= 2.
# The last prime of N, if it has exponent one, is solved exactly from P: l = (sigma(P) - E) / (2P - sigma(P)), any size.
# Large primes (>= PMAX, the table): with B <= PMAX^3 / 1 they occur at most twice; two terminal large singletons are
# solved from (d p - s)(d q - s) = d(s - E) + s^2 by factoring, and a terminal large square from d l^2 - s l - (s - E) = 0.
# Optional E = 6 mod-3 rule (RULE3): if 9 | N then v3(sigma(N)) = v3(N+3) = 1, so prefixes with v3(sigma(P)) > 1 are cut.
import sys, bisect
import numpy as np
from math import isqrt, log
from sympy import isprime, divisors, nextprime
B = int(sys.argv[1]); E = int(sys.argv[2]); RULE3 = len(sys.argv) > 3 and sys.argv[3] == 'rule3'
PMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10**7
ALLOW5 = len(sys.argv) > 5 and sys.argv[5] == 'allow5'   # validation mode only
assert B <= PMAX**3 and E <= 10
sv = np.ones(PMAX+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PMAX)+1):
    if sv[i]: sv[i*i::i] = False
PR = [int(x) for x in np.nonzero(sv)[0] if x > 5 or (ALLOW5 and x == 5)]
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def ub_rest(i, room):
    u = 1.0; prod = 1; j = i
    while j < len(PR) and prod * PR[j] <= room:
        prod *= PR[j]; u *= PR[j]/(PR[j]-1); j += 1
    if j == len(PR) and prod < room:
        u *= (1 + 1/PMAX) ** (log(room/prod)/log(PMAX) + 1)
    return u
sols = set(); nodes = 0
def record(N):
    sols.add(N)
def dfs(i, P, s, c3, a3, last):
    global nodes
    nodes += 1
    ex = s - 2*P
    if ex == E: record(P); return
    if ex > 0: return
    d = -ex
    # terminal singleton of any size
    if s > E and (s - E) % d == 0:
        l = (s - E)//d
        if l > last and (l != 5 or ALLOW5) and l != 3 and P*l <= B and isprime(l): record(P*l)
    # two terminal large singletons p < q, both >= PMAX
    if P * PMAX * PMAX <= B:
        T = d*(s - E) + s*s
        for a in divisors(T):
            if a*a >= T: break
            if (a + s) % d: continue
            p = (a + s)//d; b = T//a
            if (b + s) % d: continue
            q = (b + s)//d
            if PMAX <= p < q and P*p*q <= B and isprime(p) and isprime(q): record(P*p*q)
        # terminal large square l^2, l >= PMAX:  d l^2 - s l - (s - E) = 0
        disc = s*s + 4*d*(s - E)
        r = isqrt(disc) if disc >= 0 else -1
        if r >= 0 and r*r == disc and (s + r) % (2*d) == 0:
            l = (s + r)//(2*d)
            if l >= PMAX and P*l*l <= B and isprime(l): record(P*l*l)
    if float(s)/P * ub_rest(i, B // P) * (1 + 1e-12) <= 2: return
    for k in range(i, len(PR)):
        l = PR[k]
        if P * l * l > B: break            # l can only be a terminal singleton: handled above
        if float(s)/P * ub_rest(k, B // P) * (1 + 1e-12) <= 2: break
        pw = 1; sp = 1; b = 0
        while True:
            b += 1; pw *= l; sp += pw
            if P * pw > B: break
            c = c3 + v3(sp)
            if RULE3 and a3 >= 2 and c > 1: continue
            dfs(k+1, P*pw, s*sp, c, a3, l)
import os
ALO, AHI = (int(x) for x in os.environ.get('AR', '1,99').split(','))   # range of the exponent of 3 (for splitting)
a = 0; pw = 1; sp = 1
while True:
    a += 1; pw *= 3; sp += pw
    if pw > B: break
    if ALO <= a <= AHI: dfs(0, pw, sp, 0, a, 3)
from sympy import divisor_sigma
for N in sols: assert int(divisor_sigma(N)) == 2*N + E and N % 3 == 0 and (N % 5 or ALLOW5)
print('3-exponent range %d..%d, ' % (ALO, AHI) + 'allow5=%s ' % ALLOW5 + 'E=%d, 3|N, 5 not dividing N, N <= %d, rule3=%s, table %d: nodes %d, solutions %d' % (E, B, RULE3, PMAX, nodes, len(sols)))
for N in sorted(sols): print(N, dict(__import__('sympy').factorint(N)))
