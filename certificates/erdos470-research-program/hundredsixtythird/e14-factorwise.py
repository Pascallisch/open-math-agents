"""Exact local controls only, not an E14 equality search."""
from math import isqrt
def prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))
def geom(p,n):
    return (pow(p,n)-1)//(p-1)
def chi(x):
    assert x%2 and x%3 and x%7
    return (1 if x%4==1 else -1)*(1 if x%3==1 else -1)*(1 if x%7 in (1,2,4) else -1)
rows=((7,7,29,'inert'),(7,19,419,'inert'),(97,11,89,'input'),(97,13,53,'inert'),(97,23,47,'inert'),(89,5,131,'inert'))
for p,n,r,reason in rows:
    v=geom(p,n)
    assert prime(n) and prime(r) and v%r==0 and chi(v)==1
    assert (chi(r)==-1 if reason=='inert' else r in (5,7,89,97))
    print(f'base {p}, label {n}: output {r}, {reason}; aggregate character +1')
assert geom(7,7)==29*4733 and prime(4733) and chi(4733)==-1
assert geom(7,13)==16148168401 and prime(16148168401) and chi(16148168401)==1
assert next(n for n in range(3,40,2) if prime(n) and n%3==1 and n not in (7,19))==13
assert next(n for n in range(3,40,2) if prime(n) and n%12 in (1,11) and n not in (11,13,23))==37
print('Positive control of full prime splitting: base 7, label 13.')
print('The tested output certificates imply the exponent floors c>=12 and e>=36.')
