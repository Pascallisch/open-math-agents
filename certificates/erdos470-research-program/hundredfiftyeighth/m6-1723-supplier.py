#!/usr/bin/env python3
"""Integer-only Lucas/Pocklington audit of a 1723-supplier local control."""
import json
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
cert=json.loads(Path(__file__).with_name('m6-1723-supplier-lucas.json').read_text())
@lru_cache(None)
def prime(n):
 if n==2:return True
 assert n>2 and n%2 and str(n) in cert
 row=cert[str(n)];fs={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in fs.items())==n-1 and all(prime(p) for p in fs)
 assert pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in fs)
 return True
A=8633;B=8064;r=9473;p=41
q=14115039801412848587700068834606653831691
b=3657373007310115109179072667911691;M=20628478106013651848863660439216640
small={2:1,3:2,7:1,13:1,19:1,1579:1,1723:1,51907:1,29909419:1}
assert all(prime(x) for x in (r,p,q,*small))
assert q==b+684250*M and q%1723==825
L=q*q+q+1; F=2*q
assert (L-1)%F==0 and F*F>L and pow(2,L-1,L)==1
assert all(gcd(pow(2,(L-1)//x,L)-1,L)==1 for x in (2,q))
R=sum(r**j for j in range(6));Z=p*q;V=r**5*Z*Z;S=R*1723*L
assert R*1723==prod(l**e for l,e in small.items())
assert gcd(V,S)==gcd(V,906465)==1
assert all(pow((A*r)%l,(l-1)//2,l)==1 for l in (*small,L) if l!=2)
assert (A*Z*Z-r)%R==0
k=(A*Z*Z-r)//R
assert k==37897462693154481469547762621487867447585755137734403547671064844160
assert k%16128==16000 and (r-1+k*r**5)%B==0
assert (V%B,S%89,S%97)==(5513,28,82)
assert (q%89,q%97,q%r,q%p,q%5)==(35,17,1,1,1)
assert A*V%1723==1 and 1723%2==1 and S%1723==0
assert 14632*r**5<A*Z*Z
res=A*V-B*S-1
assert res==9367379446143036991591265945672083642944765682328407791361034041538425305063405065355102771715016013225984
print('q',q,'L',L,'k',k)
print('Lucas nodes',len(cert),'L Pocklington base 2; all odd output signs +1')
print('V mod 8064, sigma mod89/97:',V%B,S%89,S%97,'AV mod1723',A*V%1723)
print('exact nonzero precursor residual:',res)
