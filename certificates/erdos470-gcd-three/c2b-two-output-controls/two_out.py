# Two odd outputs: abundant controls from two pure repunit-prime blocks plus Mersenne singletons.
from sympy import isprime, factorint, primerange, divisors
from fractions import Fraction as F
from itertools import combinations
R = lambda p, m: (p**m - 1)//(p - 1)
def sig(n): 
    s = 1
    for p, e in factorint(n).items(): s *= R(p, e + 1)
    return s
def odd_out(n):
    s = sig(n)
    while s % 2 == 0: s //= 2
    return sorted(factorint(s)) if s > 1 else []
# pure repunit-prime blocks p^(m-1): R_m(p) prime > 313, p<50, m prime <= 31
blocks = [(p, m, R(p, m)) for p in primerange(3, 50) for m in primerange(3, 32) if R(p, m) > 313 and isprime(R(p, m))]
mers = [3, 7, 31, 127, 8191]
found = []
for (p1, m1, l1), (p2, m2, l2) in combinations(blocks, 2):
    if p1 == p2 or l1 == l2: continue
    core = p1**(m1-1) * p2**(m2-1)
    singles = [q for q in mers if q not in (p1, p2)]
    N = core
    for q in singles: N *= q
    I = F(sig(N), N)
    if I > 2 and odd_out(N) == sorted([l1, l2]):
        found.append((float(I), N, (p1, m1, l1), (p2, m2, l2), singles))
found.sort(key=lambda t: t[1])
print('abundant two-output controls found:', len(found))
for t in found[:8]:
    print('I=%.5f N=%d blocks %s %s singles %s' % t)
