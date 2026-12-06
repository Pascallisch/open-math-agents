"""Recount classes without using the incoming Node.js implementation."""
from itertools import permutations
from fractions import Fraction
from math import gcd

par=[0,0]
for a in permutations(range(7)):
    if any(i==p for i,p in enumerate(a)):
        continue
    inv=sum(a[i]>a[j] for j in range(7) for i in range(j))
    par[inv%2]+=1
assert par==[930,924]
assert Fraction(930,2520)>Fraction(sum(par),5040)==Fraction(103,280)
for ell in (7,13,31,61,97,127):
    for a in range(1,ell):
        orders=[m for m in range(1,ell) if (ell-1)%m==0 and pow(a,m,ell)==1
                and all(pow(a,m//p,ell)!=1 for p in range(2,m+1)
                        if m%p==0 and all(p%j for j in range(2,int(p**0.5)+1)))]
        assert len(orders)==1
    assert sum(sum(gcd(j,m)==1 for j in range(1,m+1)) for m in range(1,ell) if (ell-1)%m==0)==ell-1
print('Even/odd derangements:',par,'; disjoint exact-order counts checked.')
