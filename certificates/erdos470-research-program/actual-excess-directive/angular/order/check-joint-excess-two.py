"""Finite checks of the state theorem's arithmetic, independent of its analytic existence proof."""
from collections import deque
from itertools import combinations
from math import gcd, prod
from sympy import primerange


def states(modulus, period):
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    initial = (1 % modulus, 1 % modulus, 0)
    found = {initial}
    queue = deque([initial])
    while queue:
        a, b, count = queue.popleft()
        for u in units:
            nxt = a*u % modulus, b*(1+u) % modulus, (count+1) % period
            if nxt not in found:
                found.add(nxt)
                queue.append(nxt)
    return found


for modulus, period in ((1, 1), (8, 3), (9, 6), (24, 2), (45, 4), (72, 6)):
    found = states(modulus, period)
    dyadic = modulus & -modulus
    persistent = {(a, b, c) for a, b, c in found if b % dyadic == 0}
    assert all(any((a, 2*(a+1) % modulus, c) in persistent for c in range(period))
               for a in range(modulus) if gcd(a, modulus) == 1 and 2*(a+1) % dyadic == 0)
    odd = modulus//dyadic
    for a, b, c in persistent:
        if modulus % 9 == 0 and period % 6 == 0 and b % 3 and a % 3:
            assert b % 9 == (pow(2, (c-1) % 6, 9)*(a+1)) % 9
    print(modulus, period, len(found), len(persistent))

literal = tuple(int(p) for p in primerange(3, 200) if p % 3 == 1)
count = 0
for size in range(1, 5):
    for qs in combinations(literal, size):
        n = prod(qs)
        sigma = prod(q+1 for q in qs)
        assert (sigma - 2**(size-1)*(n+1)) % 9 == 0
        count += 1
print('literal prime lists checked modulo 9:', count)
p, q = 349, 30871
assert (p*q, (p+1)*(q+1), gcd(p*q, (p+1)*(q+1))) == (10773979, 10805200, 1)
assert ((p+1)*(q+1)-2*p*q) % (9*5*343) == 2
print('independent mixed-valuation control passes')
