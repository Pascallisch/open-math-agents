#!/usr/bin/env python3
"""One member of the Dirichlet family; no rank or range census."""
from itertools import product
from math import gcd,isqrt,prod
r=19697207; mod=1036695
assert r%mod==2 and all(r%d for d in range(2,isqrt(r)+1))
factors={3:2,5:2,11:1,61:1,103:1}
N0=prod(p**a for p,a in factors.items())
sig0=prod(sum(p**j for j in range(a+1)) for p,a in factors.items())
E0=sig0-2*N0
assert (N0,sig0,E0)==(15550425,31182528,81678) and gcd(N0,E0)==3
N=N0*r*r; sig=sig0*(r*r+r+1); E=sig-2*N
assert E==E0*r*r+sig0*(r+1) and gcd(N,E)==3
K=225*r*r; D=47*r*r-403*r-403
assert 0<4*D<K<5*D and K%D!=0
core=[prod(p**a for p,a in zip(factors,exp)) for exp in product(*(range(t+1) for t in factors.values()))]
assert len(core)==len(set(core)) and sum(core)==sig0
reserve=core+[r*d for d in core]
top=[r*r*671*d for d in (9,15,75)]
top +=[r*r*61*d for d in (3,5,15,45)]
top +=[r*r*103*d for d in (3,5,9,15,75)]
top +=[r*r*d for d in (5,75)]
w=reserve+top
assert len(w)==len(set(w)) and all(d<N and N%d==0 for d in w) and sum(w)==E
assert sig0*(r+1)+77710*r*r <= E <= sig0*(r+1)+84518*r*r
print('r',r,'N',N,'E',E,'gcd(N,E)',gcd(N,E),'D does not divide K')
print('E equals the sum of',len(w),'distinct proper divisors; N0 is proper abundant')
print('scaled actual excess',E0,'lies in lattice band [77710,84518]')
