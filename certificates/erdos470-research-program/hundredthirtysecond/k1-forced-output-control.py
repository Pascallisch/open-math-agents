#!/usr/bin/env python3
"""Bounded, reproducible local control; requires sympy. No witness claimed."""
from sympy import factorint, isprime, legendre_symbol
from math import gcd
q=10711
ps=[71,509,2957]
assert all(isprime(x) for x in [q,*ps])
S=sum(q**i for i in range(4)); V=q**3
print('q+1 factors:',factorint(q+1))
print('q^2+1 factors:',factorint(q*q+1))
for p in ps:
    f=p*p+p+1
    print('square block:',p,'mod 7:',p%7,'output factors:',factorint(f))
    assert p%3==2 and p%7 not in (2,4)
    V*=p*p; S*=f
assert all(legendre_symbol(105%l,l)==1 for l in factorint(q+1) if l!=2)
assert all(legendre_symbol(210%l,l)==1 for l in factorint(q*q+1) if l!=2)
assert all(legendre_symbol((-105*q)%l,l)==1 for l in factorint(S) if l not in (2,13))
assert gcd(V,S)==1
R=13*S-15*V-7
assert R%(32*3*5*7*13)==0
print('V:',V,'sigma(V):',S,'residual:',R)
print('residual divisible by',32*3*5*7*13,':',R//(32*3*5*7*13))
