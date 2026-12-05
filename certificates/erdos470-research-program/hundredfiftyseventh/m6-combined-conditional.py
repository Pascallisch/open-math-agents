#!/usr/bin/env python3
"""Integer audit; L primality conditional on an independent proof of q."""
import json
from math import gcd,prod
from functools import lru_cache
from pathlib import Path
cert=json.loads(Path(__file__).with_name('m6-square-clean-strong-lucas.json').read_text())
@lru_cache(None)
def prime(n):
 if n==2:return True
 row=cert[str(n)];f={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in f.items())==n-1 and all(prime(p) for p in f)
 assert pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in f)
 return True
r=9473;p=41;q=6852312104203842528931914338487836171;A=8633;B=8064
base={2:1,3:2,7:1,13:1,19:1,1579:1,1723:1,51907:1,29909419:1}
assert all(prime(x) for x in (r,p,*base))
R=sum(r**j for j in range(6));Z=p*q;V=r**5*Z*Z;L=q*q+q+1;S=R*1723*L
assert R*1723==prod(l**e for l,e in base.items())
assert L==46954181173418492072661805403624064043619020451176024393869738064223777413
assert (A*Z*Z-r)%R==0
k=(A*Z*Z-r)//R
assert k==8931413392578598917778885553253663509314930798498146077457280
assert k%16128==16000 and (r-1+k*r**5)%B==0
assert V%B==5513 and (S%89,S%97)==(28,82)
assert (q%89,q%97,q%r,q%p,q%5)==(35,17,1,1,1)
assert gcd(V,S)==gcd(V,906465)==1 and 14632*r**5<A*Z*Z
assert all(pow((A*r)%l,(l-1)//2,l)==1 for l in base if l!=2)
assert pow((A*r)%L,(L-1)//2,L)==1
# These Pocklington checks prove L prime IF q is prime; q itself is not proved here.
assert (L-1)%(2*q)==0 and (2*q)**2>L and pow(2,L-1,L)==1
assert all(gcd(pow(2,(L-1)//s,L)-1,L)==1 for s in (2,q))
res=A*V-B*S-1
assert res==2207639569858587301366714653252551151617130295435065550684703665062136728654273368982356196040341504
print('q',q,'L',L,'k',k)
print('identity, congruences, gcd and Pocklington conditions verified')
print('L primality and its Legendre character are conditional on a proof that q is prime')
print('exact nonzero precursor residual',res)
