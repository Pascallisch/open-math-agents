#!/usr/bin/env python3
from math import isqrt

def divisors(n):
 return sorted({x for d in range(1,isqrt(n)+1) if n%d==0 for x in (d,n//d)})
n=23082885;q=3;h=n//q**2
assert n==3**2*5*7*127*577 and h==2564765
assert sum(divisors(n))-2*n==246
for p,want in [(3,1183662),(5,1538818),(7,824358),(127,2838),(577,138)]:
 m=n//p; assert 2*m-sum(divisors(m))==want>0
D=[d for d in divisors(h) if d<=246]
assert D==[1,5,7,35,127]
rows=D+[q*d for d in D if q*d<=246]
bits=1
for d in rows: bits|=bits<<d
assert not bits>>246&1
witness=[127,105,9,5]
assert sum(witness)==246 and len(set(witness))==len(witness)
assert all(n%d==0 and d<n for d in witness)
print('H',h,'two-row small divisors',rows,'E',246,'unrepresented')
print('three-row witness',witness,'all five prime deletions deficient')
