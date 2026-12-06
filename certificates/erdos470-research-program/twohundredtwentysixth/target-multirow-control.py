#!/usr/bin/env python3
from math import isqrt

def divisors(n):
    lo = [d for d in range(1, isqrt(n)+1) if n%d == 0]
    return sorted(set(lo + [n//d for d in lo]))

def sigma(n):
    return sum(divisors(n))

n=15015
E=sigma(n)-2*n
proper=divisors(n)[:-1]
assert E==2226
assert not [(a,E-a) for a in proper if a<E-a and E-a in proper]
primes=[3,5,7,11,13]
defects={p:2*(n//p)-sigma(n//p) for p in primes}
assert all(d>0 for d in defects.values())
bits=1
for d in divisors(105)[:-1]:
    bits |= bits << d
assert all((bits>>x)&1 for x in range(18,70))
for val in (19,61,69):
    assert (bits>>val)&1
assert 1155+11*19+13*61+69==E
assert (E-13*61)==1433 and 61<=E//13
print('N:',n,'excess:',E,'defects:',defects)
print('no two-divisor representation; three-row and F certificate verified')
