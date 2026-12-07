# Exact search: all odd N <= B with sigma(N) = 2N + E, v3(N) = 1 exactly, 5 not dividing N (validation mode may allow 5).
# Node P = a unitary divisor of N built from 3 and then primes in increasing order (exact integers).
# Cuts, each valid for every unitary extension:
#   excess:  sigma(P) - 2P > 0 and != E  =>  every extension has excess > E;
#   gcd:     sigma(P) | sigma(N) = 2N + E and P | N, so g = gcd(P, sigma(P)) divides E; a later prime l dividing
#            sigma(P) (with l not dividing E) is impossible, since then l | gcd(P l^b, sigma(P l^b));
#   index:   I(P) times the index factor of the smallest remaining primes that fit in B/P must exceed 2.
# Terminal block of ANY height, solved in closed form from a strictly deficient prefix A (S = sigma(A), d = 2A - S):
#   singleton r = (S - E)/d;
#   height e >= 2: R_e (2A - d r) = d + E with R_e = 1 + r + ... + r^(e-1) >= r + 1, so l = 2A - d r lies in
#   [1, (d+E)/(r+1)]; every r with that property is tried (for E <= 6 and r >= 7 only r = floor(2A/d) can qualify),
#   and r^e = R_e (r - 1) + 1 is checked to be an exact prime power of a prime r > last.
# Non-terminal blocks are branched only when they leave room for a larger base.  Large primes (>= PMAX, B <= PMAX^3):
# a non-terminal large prime forces exactly one more, terminal, singleton: (dp - s)(dq - s) = d(s - E) + s^2 is factored.
import sys, os
import numpy as np
from math import isqrt, gcd, log
from sympy import isprime, divisors, integer_nthroot
B = int(sys.argv[1]); E = int(sys.argv[2]); PMAX = int(sys.argv[3]); ALLOW5 = len(sys.argv) > 4 and sys.argv[4] == 'allow5'
assert B <= PMAX**3 and 1 <= E <= 40   # excess cut: an odd abundant prefix has sigma(P) > 1890, so excess' > E
AV = [int(x) for x in os.environ.get('V3', '1').split(',')]   # exponents of 3 (validation may list several; production = 1)
sv = np.ones(PMAX+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PMAX)+1):
    if sv[i]: sv[i*i::i] = False
PR = [int(x) for x in np.nonzero(sv)[0] if x > 5 or (ALLOW5 and x == 5)]
def ub_rest(i, room):
    u = 1.0; prod = 1; j = i
    while j < len(PR) and prod * PR[j] <= room:
        prod *= PR[j]; u *= PR[j]/(PR[j]-1); j += 1
    if j == len(PR) and prod < room: u *= (1 + 1/PMAX) ** (log(room/prod)/log(PMAX) + 1)
    return u
sols = set(); cnt = {'nodes': 0, 'gcd_cut': 0, 'excess_cut': 0, 'index_cut': 0, 'term_single': 0, 'term_power': 0, 'two_large': 0}
def ok_prime(r, last):
    return r > last and r != 3 and (r != 5 or ALLOW5) and isprime(r)
def terminals(P, s, last):
    d = 2*P - s
    if s > E and (s - E) % d == 0:                       # singleton
        r = (s - E)//d; cnt['term_single'] += 1
        if P*r <= B and ok_prime(r, last): sols.add(P*r)
    r = 2*P//d                                           # height >= 2
    while r >= 3:
        l = 2*P - d*r
        if l <= 0: r -= 1; continue
        if l*(r + 1) > d + E: break
        cnt['term_power'] += 1
        if (d + E) % l == 0:
            R = (d + E)//l; re = R*(r - 1) + 1
            if P*re <= B and r > last:
                e = 2; pw = r*r
                while pw < re: pw *= r; e += 1
                if pw == re and ok_prime(r, last): sols.add(P*re)
        r -= 1
    if P*PMAX*PMAX <= B:                                  # large non-terminal singleton p, then terminal singleton q
        T = d*(s - E) + s*s; cnt['two_large'] += 1
        for a in divisors(T):
            if a*a >= T: break
            if (a + s) % d: continue
            p = (a + s)//d; b = T//a
            if (b + s) % d: continue
            q = (b + s)//d
            if PMAX <= p < q and P*p*q <= B and ok_prime(p, last) and ok_prime(q, p): sols.add(P*p*q)
def dfs(i, P, s, last):
    cnt['nodes'] += 1
    ex = s - 2*P
    if ex == E: sols.add(P); return
    if ex > 0: cnt['excess_cut'] += 1; return
    if E % gcd(P, s): cnt['gcd_cut'] += 1; return
    terminals(P, s, last)
    if float(s)/P * ub_rest(i, B // P) * (1 + 1e-12) <= 2: cnt['index_cut'] += 1; return
    for k in range(i, len(PR)):
        l = PR[k]
        if P * l * (l + 2) > B: break                     # l cannot be followed by a larger base
        if s % l == 0 and E % l: continue                 # gcd rule: l | sigma(P) is impossible
        if float(s)/P * ub_rest(k, B // P) * (1 + 1e-12) <= 2: break
        pw = l; sp = 1 + l
        while P * pw * (l + 2) <= B:                      # non-terminal block l^b: room for a larger base
            dfs(k+1, P*pw, s*sp, l)
            pw *= l; sp += pw
for a in AV: dfs(0, 3**a, (3**(a+1) - 1)//2, 3)
from sympy import divisor_sigma, factorint
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
for N in sols: assert int(divisor_sigma(N)) == 2*N + E and v3(N) in AV and (N % 5 or ALLOW5)
print('v3(N) in %s, E=%d,' % (AV, E) + ' N <= %d, table %d, allow5=%s: %s, solutions %d' % (B, PMAX, ALLOW5, cnt, len(sols)))
for N in sorted(sols): print(N, dict(factorint(N)))
