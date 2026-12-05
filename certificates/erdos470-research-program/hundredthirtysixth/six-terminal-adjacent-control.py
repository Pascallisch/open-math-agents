"""Exact six-terminal control for adjacent-ratio rather than global-ratio grouping."""
from fractions import Fraction
from math import prod
from sympy import isprime
X,Y,d,G,F=9405,29169504045,90,45,8
p=(2592844873,2787308171,3241056029,3500340517,4901160191,14703480573049)
old=((3,2),(5,1),(11,1),(19,1),(211,1),(14699,1))
assert isprime(211) and isprime(14699) and all(isprime(q) for q in p)
assert all(p[i]<p[i+1] for i in range(len(p)-1))
fac=old+tuple((q,1) for q in p)
assert len({q for q,e in fac})==len(fac) and prod(q**e for q,e in old)==Y
S=prod(sum(q**j for j in range(e+1)) for q,e in old)
assert S==2*Y-d
C=min(Fraction(X-d,2),Fraction(S,d))
assert S-Y-2*F+1>=2*p[0] and S>=2*p[0]
assert max(Fraction(v,u) for u,v in zip(p,p[1:]))<=C < Fraction(p[-1],p[0])
Z=Y*prod(p[:-1])
D5=2*Z-S*prod(q+1 for q in p[:-1])
assert D5==46071034910012349504966523036608376238610
N=Y*prod(p)
E=S*prod(q+1 for q in p)-2*N
assert E==23442490288464911260213398735093002947457117435785841098110
ds=[1]
for q,e in fac:ds=[x*q**j for x in ds for j in range(e+1)]
ds.sort()
coins=[]
r=E
for x in reversed(ds[:-1]):
    if r<100:break
    if x<=r:coins.append(x);r-=x
assert r==19 and 19 not in coins
coins.append(19)
assert len(coins)==len(set(coins))==32
assert sum(coins)==E and all(0<x<N and N%x==0 for x in coins)
print('6-terminal positive control with all 5-terminal prefixes deficient')
print('global ratio >', C,'max adjacent ratio =', Fraction(p[-1],p[-2]))
print('true D5',D5,'true E',E,'coins',len(coins))

# Independent bounded-composition check of the discrete sorted ratio argument.
from itertools import product
vectors=[(2,1,2,1),(1,2,1,3),(3,1,2,1)]
primes=(3,11,47,179)
ratio=max(Fraction(b,a) for a,b in zip(primes,primes[1:]))
for caps in vectors:
    degrees={}
    for v in product(*(range(a+1) for a in caps)):
        weight=prod(q**e for q,e in zip(primes,v))
        degrees.setdefault(sum(v),[]).append(weight)
    for row in degrees.values():
        row.sort()
        assert all(Fraction(b,a)<=ratio for a,b in zip(row,row[1:]))
print('bounded-composition exact sorted ratios checked for 3 independent capacity grids')
