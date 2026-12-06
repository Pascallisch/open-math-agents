#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))

def sigma(n):
    return sum(divisors(n))

k, p, n, g = 1365, 11, 15015, 3
s = sigma(k) - k
delta = k - s
proper_sums = 1
for d in divisors(k)[:-1]:
    proper_sums |= proper_sums << d
width = s - 2*g + 1
assert ((proper_sums >> g) & ((1 << width) - 1)) == (1 << width) - 1
assert (proper_sums >> 5) & 1
assert not (delta + 2*g - 1 <= p <= s - 2*g + 1)
assert delta + 2*g - 1 <= 5*p <= s - 2*g + 1
primes = [3, 5, 7, 11, 13]
defects = {q: 2*(n//q) - sigma(n//q) for q in primes}
assert all(x > 0 for x in defects.values())
excess = sigma(n) - 2*n
assert excess == 2226 and k+g <= excess <= k+s-g
print('K, p, s, delta, excess:', k, p, s, delta, excess)
print('all predecessor defects:', defects)
print('verified intervals:', (g,s-g), (5*p+g,5*p+s-g), (k+g,k+s-g))
