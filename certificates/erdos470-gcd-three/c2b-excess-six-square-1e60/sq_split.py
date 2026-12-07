# Exact search, square branch of the v3 = 1 lane: all odd N = 3^a * m^2 <= B (3 not dividing m; 5 not dividing m unless
# allow5) with sigma(N) = 2N + E.  Production: a = 1, E = 6, RULE=1.  Every prime other than 3 has an EVEN exponent.
# Node P = 3^a times complete blocks l^b (b even) of primes in increasing order (exact integers).
# Cuts, each valid for every unitary extension Q > 1 (sigma(Q) >= Q + 1):
#   excess:  ex = sigma(P) - 2P > 0  =>  excess(PQ) = ex*sigma(Q) + 2P(sigma(Q) - Q) >= 2ex + 2P, so cut when 2ex + 2P > E;
#   gcd:     gcd(P, sigma(P)) | E, and a later prime l | sigma(P) with l not dividing E is impossible;
#   index:   I(P) times the index factor of the smallest remaining primes whose SQUARES fit in B/P must exceed 2.
#   RULE (production only; proof in README): sigma(m^2) = 3(m^2 + 1)/2, so v3(sigma(m^2)) = 1 and every other prime of
#            sigma(m^2) is 1 mod 4.  Hence for every block, sigma(l^b) / 3^v3 is 1 mod 4 and has no prime factor q = 3 mod 4,
#            and the v3 of all blocks together is at most 1 (exactly 1 at the end).
# Terminal block r^e (e even, r prime > last) in closed form from a deficient prefix (S = sigma(A), d = 2A - S):
#   R (2A - d r) = d + E with R = 1 + r + ... + r^(e-1), r^e = R (r - 1) + 1.
# Non-terminal blocks only when a larger square still fits.  Primes above PMAX: one (terminal) is solved in closed form;
# two or more are excluded at every uncut node by the exact test (2P - s) * PMAX >= 2.002 * P * k, where k is the most
# blocks of primes > PMAX that fit in B/P (k >= 2): their index factor is at most (1 + 1/PMAX)^k <= 1 + 1.001 k/PMAX,
# so s * that <= 2P.  A node failing the test is counted as 'uncovered'; the run is complete only if that count is 0.
import sys, os
# SPLIT=j/K: identical traversal; depth-SD children (env SD, default 2) are dealt round-robin (global counter) to K workers; nodes of
# depth < SD are counted, terminal-checked and recorded only by worker 0.  Summed counts equal the unsplit run.
import numpy as np
from math import isqrt, gcd, log
from sympy import isprime, factorint
B = int(sys.argv[1]); E = int(sys.argv[2]); PMAX = int(sys.argv[3]); ALLOW5 = len(sys.argv) > 4 and sys.argv[4] == 'allow5'
RULE = os.environ.get('RULE', '0') == '1'
SJ, SK = [int(x) for x in os.environ.get('SPLIT', '0/1').split('/')]
C2 = [0]; SD = int(os.environ.get('SD', '2'))
AV = [int(x) for x in os.environ.get('V3', '1').split(',')]
if RULE: assert AV == [1] and E == 6   # the rule does not use 5 not dividing m
sv = np.ones(PMAX+1, dtype=bool); sv[:2] = False
for i in range(2, isqrt(PMAX)+1):
    if sv[i]: sv[i*i::i] = False
PR = [int(x) for x in np.nonzero(sv)[0] if x > 5 or (ALLOW5 and x == 5)]
LOG2 = np.concatenate([[0.0], np.cumsum([2*log(p) for p in PR])])          # log of product of squares
IDX = np.concatenate([[0.0], np.cumsum([log(p/(p-1)) for p in PR])])        # log of index bound
BAD = [q for q in PR[:400] if q % 4 == 3]                                    # small primes 3 mod 4 (3 itself excluded)
def ub_rest(i, room):
    # largest j with prod_{i<=t<j} PR[t]^2 <= room; bound on the index factor of any set of distinct primes PR[>= i]
    lr = log(room) + 1e-9
    j = int(np.searchsorted(LOG2, LOG2[i] + lr, side='right')) - 1
    u = IDX[j] - IDX[i]
    if j == len(PR):
        extra = lr - (LOG2[j] - LOG2[i])
        if extra > 0: u += (extra/(2*log(PMAX)) + 1) * log(1 + 1/PMAX)
    return np.exp(u)
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def rule_ok(sb):
    c = v3(sb); r = sb // 3**c
    if c > 1 or r % 4 != 1: return False, c
    for q in BAD:
        if r % q == 0: return False, c
    return True, c
sols = set(); cnt = {'nodes': 0, 'gcd_cut': 0, 'excess_cut': 0, 'index_cut': 0, 'rule_cut': 0, 'term_power': 0, 'uncovered': 0}
def terminals(P, s, last):
    d = 2*P - s
    r = 2*P//d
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
                if pw == re and e % 2 == 0 and r != 3 and (r != 5 or ALLOW5) and isprime(r): sols.add(P*re)
        r -= 1
def dfs(i, P, s, last, c3, depth=0):
    mine = depth >= SD or SJ == 0
    if depth == SD:
        C2[0] += 1
        if (C2[0] - 1) % SK != SJ: return
    if mine: cnt['nodes'] += 1
    ex = s - 2*P
    if ex == E and mine: sols.add(P)
    if ex > 0 and 2*ex + 2*P > E:
        if mine: cnt['excess_cut'] += 1
        return
    if E % gcd(P, s):
        if mine: cnt['gcd_cut'] += 1
        return
    if ex < 0 and mine: terminals(P, s, last)
    if ex < 0 and (2*P - s) * 10**11 > P and float(s)/P * ub_rest(i, B // P) * (1 + 1e-12) <= 2:
        if mine: cnt['index_cut'] += 1
        return
    kl = 0; room = B // P; t = PMAX*PMAX
    while t <= room: kl += 1; room //= PMAX*PMAX
    if mine and kl >= 2 and (2*P - s) * PMAX * 1000 < 2002 * P * kl:
        cnt['uncovered'] += 1; print('UNCOVERED', P, s, last, kl, file=sys.stderr)
    for k in range(i, len(PR)):
        l = PR[k]
        if P * l*l * (l + 2)**2 > B: break
        if s % l == 0 and E % l: continue
        if (2*P - s) * 10**11 > P and float(s)/P * ub_rest(k, B // P) * (1 + 1e-12) <= 2: break
        pw = l*l; sb = 1 + l + pw
        while P * pw * (l + 2)**2 <= B:
            if RULE:
                ok, c = rule_ok(sb)
                if ok and c + c3 <= 1: dfs(k+1, P*pw, s*sb, l, c3 + c, depth + 1)
                elif depth + 1 >= SD + 1 or SJ == 0: cnt['rule_cut'] += 1
            else: dfs(k+1, P*pw, s*sb, l, 0, depth + 1)
            sb += pw*l + pw*l*l; pw *= l*l
for a in AV: dfs(0, 3**a, (3**(a+1) - 1)//2, 3, 0)
from sympy import divisor_sigma
for N in sols:
    m2 = N // 3**v3(N)
    assert int(divisor_sigma(N)) == 2*N + E and v3(N) in AV and isqrt(m2)**2 == m2 and (N % 5 or ALLOW5)
print('split %d/%d, square branch,' % (SJ, SK) + ' v3(N) in %s, E=%d, N <= %d, table %d, allow5=%s, rule=%s: %s, solutions %d'
      % (AV, E, B, PMAX, ALLOW5, RULE, cnt, len(sols)))
for N in sorted(sols): print(N, dict(factorint(N)))
