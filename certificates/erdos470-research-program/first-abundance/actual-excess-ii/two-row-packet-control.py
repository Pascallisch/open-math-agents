#!/usr/bin/env python3
"""One exact primitive odd abundant control; no census."""
from math import prod, gcd
factors={3:4,7:1,19:1,31:1,43:1,67:1,73:1,79:1,103:1,109:1}
N=prod(p**a for p,a in factors.items())
sig=prod(sum(p**j for j in range(a+1)) for p,a in factors.items())
E=sig-2*N
assert N==62295300628704927 and E==944348085822146
assert gcd(N,E)==1 and E>0
for p,a in factors.items():
    deleted=sig//sum(p**j for j in range(a+1))*sum(p**j for j in range(a))
    assert deleted<2*(N//p)
coins=[929780606398581,14065319627163,492262290723,9832393287,64986717,123291,2289,63,31,1]
assert len(coins)==len(set(coins))==10
assert all(0<d<N and N%d==0 for d in coins) and sum(coins)==E
rowmass=1+sum(factors)
assert rowmass==535 and rowmass<E
print('N',N,'sigma',sig,'actual excess',E,'gcd(N,E)',gcd(N,E))
print('all immediate deletions deficient; unit and prime rows mass',rowmass)
print('ten distinct proper divisors',*coins)
