"""Independent factor-pair verification for 385*p*q*r - 384*sigma(p*q*r) = 1."""
from fractions import Fraction
from sympy import divisors, isprime, primerange

# Each prime divisor exceeds 384 since the target abundancy is below 385/384.
# The smallest prime is below 1201 by this decreasing upper vs increasing lower bound.
assert Fraction(1201, 1200)**3 < Fraction(385, 384) - Fraction(1, 384*1201**3)
pairs = []
for p in primerange(385, 1201):
    a = p - 384
    b = 384 * (p + 1)
    product = b*b + a*(b+1)
    # (a*q-b)*(a*r-b) = product. Each factor is positive from
    # (a*q-b)*r = b*(q+1)+1 and q < r.
    for left in divisors(product):
        right = product // left
        if left >= right:
            break
        q, qrem = divmod(left+b, a)
        r, rrem = divmod(right+b, a)
        if qrem or rrem or q <= p or not isprime(q) or r % 2 == 0:
            continue
        assert 385*p*q*r - 384*(p+1)*(q+1)*(r+1) == 1
        pairs.append((p, q, r))
print("All candidates with prime p < q and odd r > q:", pairs)
assert pairs == [(547, 1291, 271878145)]
assert 271878145 == 385*547*1291
