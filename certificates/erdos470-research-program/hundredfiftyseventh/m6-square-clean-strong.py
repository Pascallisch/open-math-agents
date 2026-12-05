#!/usr/bin/env python3
"""Integer-only primality and identity certificate for the stronger local control."""
import json
from math import gcd,prod
from functools import lru_cache
from pathlib import Path
cert=json.loads(Path(__file__).with_name('m6-square-clean-strong-lucas.json').read_text())
@lru_cache(None)
def prime(n):
 if n==2:return True
 assert n>2 and n%2 and str(n) in cert
 row=cert[str(n)];fs={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in fs.items())==n-1 and all(prime(p) for p in fs)
 assert pow(a,n-1,n)==1
 assert all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in fs)
 return True
r=9473;p=41;q=1437488828916334639166987;A=8633;B=8064
basef={2:1,3:2,7:1,13:1,19:1,1579:1,1723:1,51907:1,29909419:1}
assert all(prime(x) for x in (r,p,q,*basef))
L=q*q+q+1
# Pocklington: known prime factorization F=2*q > sqrt(L), witness a=2.
F=2*q
assert (L-1)%F==0 and F*F>L and pow(2,L-1,L)==1
assert all(gcd(pow(2,(L-1)//s,L)-1,L)==1 for s in (2,q))
R=sum(r**j for j in range(6));Z=p*q;V=r**5*Z*Z
S=R*(p*p+p+1)*L
assert R*1723==prod(l**e for l,e in basef.items())
assert gcd(V,S)==1 and gcd(V,906465)==1
for ell in (*basef,L):
 if ell!=2:assert pow((A*r)%ell,(ell-1)//2,ell)==1
assert (A*Z*Z-r)%R==0
k=(A*Z*Z-r)//R
assert k==393056404065624260953695537171846016 and k%16128==16000
assert (r-1+k*r**5)%B==0 and V%B==5513
actual=(p*p+p+1)*L;target=(r-1+k*r**5)//B
assert actual==3560362631605696705918949522440786052737468628745511
assert target-actual==157916969684826422336803791693222480784455202350504
assert (S%89,S%97)==(58,6)
res=A*V-B*S-1
assert res==B*R*(target-actual)
assert res==97154485260151571359543140453986774345319494326321614769265937399011149824
assert 14632*r**5<A*Z*Z
print('q',q,'L',L,'k',k)
print('k mod 16128',k%16128,'V mod 8064',V%B,'gcd',gcd(V,S))
print('odd-output characters all +1; sigma mod 89,97',S%89,S%97)
print('precursor residual',res,'Lucas nodes',len(cert),'Pocklington base',2)
