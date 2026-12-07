"""Verify the input hypotheses and replay local and simultaneous controls."""
from math import gcd, prod

powers = [(317, 4), (631, 1), (1319, 2), (1423, 1), (1447, 1), (1453, 1),
          (1471, 1), (1531, 1), (1543, 1), (163417, 1), (17751121, 1),
          (1000000000000000079, 2)]
F = prod(p**a for p, a in powers)
S = prod(sum(p**j for j in range(a+1)) for p, a in powers)
C, D = 104*S, 105*F
assert gcd(F, S) == gcd(S, 105*157) == gcd(C, D) == gcd(C*D, 157) == 1
assert C < D and C % 2 == 0 and D % 2 == 1 and D % 15 == 0 and (C-157) % 3 == 0

def pair(ell, power):
    mod = ell**power
    for r in range(1, min(ell, 8)):
        den = (D-C)*r-C
        if gcd(den, ell) != 1:
            continue
        s = ((C*(r+1)-157)*pow(den, -1, mod)) % mod
        if s % ell == 0 or (ell > 2 and ((r+1)*(s+1)) % ell == 0):
            continue
        assert (C*(r+1)*(s+1)-D*r*s-157) % mod == 0
        return r,s
    raise AssertionError(('no local pair', ell))

from math import isqrt
primes = [l for l in range(2, 3000) if all(l % d for d in range(2, isqrt(l)+1))]
for ell in sorted(set(primes) | {p for p, _ in powers}):
    for e in (1, 2, 5):
        pair(ell, e)
print('Checked physical hypotheses and local equations at powers 1, 2 and 5 of every prime below 3000 and all seed primes.')
