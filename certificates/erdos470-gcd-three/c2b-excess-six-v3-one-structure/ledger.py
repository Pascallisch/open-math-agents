# Checks Theorem T1 and the ledger identities on every odd solution M <= LIM of 2 sigma(M) = 3(M + 1) (from sieveM.out).
import sys, re
from sympy import factorint, divisor_sigma
def v(p, n):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
for line in open(sys.argv[1]):
    if line.startswith('count'): continue
    M = int(line.split()[0]); f = factorint(M); s = int(divisor_sigma(M)); assert 2*s == 3*(M + 1)
    odd = {l: a for l, a in f.items() if a % 2}; t = v(2, M + 1)
    sq = not odd
    T1 = sq or M % 8 == 7
    led = sum(v(2, l + 1) + v(2, a + 1) - 1 for l, a in odd.items()) == t - 1
    n3 = sum(1 for l, a in odd.items() if l % 4 == 3)
    kbound = sq or len(odd) <= t - 2
    out = [M, f, 'square' if sq else 'M%8=' + str(M % 8), 'T1', T1, 'ledger2', led, '#odd(l=3 mod 4)', n3, 'k', len(odd), '<= t-2 =', t - 2, kbound]
    if M % 3:
        car = [l for l, a in f.items() if (l % 3 == 1 and v(3, a + 1) >= 1) or (l % 3 == 2 and a % 2)]
        if M % 3 == 1: r3 = len(car) == 1 and v(3, s) == 1 and all(f[l] % 2 == 0 for l in f if l % 3 == 2)
        else: r3 = v(3, s) == 1 + v(3, M + 1) and sum(1 for l in f if l % 3 == 2 and f[l] % 2) % 2 == 1
        out += ['3-free mod-3 rule', r3, 'gcd(M,sigma)=', __import__('math').gcd(M, s)]
    print(*out)
