# Deeper output-prime sieve (same law as law.py), marking residue classes with bytearray slices.
import sys
from sympy import isprime, primerange
from math import gcd, log
B = 9*313*17047**4*2159636974787**2
L = int(sys.argv[1]); X = int(sys.argv[2])
mark = bytearray(X)
nl = nb = 0
checkpoints = {int(c) for c in sys.argv[3:]}
fresh = [p for p in primerange(71, X) if p not in (313,17047) and p % 313 != 1]
def report(lim):
    s = sum(log(p/(p-1)) for p in fresh if not mark[p]); k = sum(1 for p in fresh if not mark[p])
    print('L=%-10d bad l used %-6d of %-6d | survivors %6d of %d (%.1f%%) | sum log p/(p-1) %.4f' % (lim, nb, nl, k, len(fresh), 100*k/len(fresh), s), flush=True)
for l in range(627, L, 626):
    if l in checkpoints or (l-1) in checkpoints: pass
    if not isprime(l): continue
    nl += 1
    a = 4*pow(B, -1, l) % l
    if pow(a, (l-1)//gcd(312, l-1), l) == 1: continue
    nb += 1
    h = 2
    while pow(h, (l-1)//313, l) == 1: h += 1
    z = pow(h, (l-1)//313, l); r = z
    for _ in range(312):
        if r < X: mark[r::l] = b'\x01' * len(range(r, X, l))
        r = r*z % l
    for c in sorted(checkpoints):
        if l < c <= l + 626*1 and c not in done if False else False: pass
report(L)
