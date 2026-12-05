#!/usr/bin/env python3
"""Exact integer-only verifier; Lucas certificates in adjacent JSON."""
from pathlib import Path
from functools import lru_cache
from math import gcd,prod
import json
cert=json.loads(Path(__file__).with_name('m6-two-squares-lucas.json').read_text())
@lru_cache(None)
def proved_prime(n):
 if n==2:return True
 assert n>2 and n%2==1 and str(n) in cert
 row=cert[str(n)];fac={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in fac.items())==n-1
 assert all(proved_prime(p) for p in fac)
 assert pow(a,n-1,n)==1
 assert all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in fac)
 return True
def jacobi(a,n):
 assert n>0 and n%2==1
 a%=n;v=1
 while a:
  while a%2==0:
   a//=2
   if n%8 in (3,5):v=-v
  a,n=n,a
  if a%4==n%4==3:v=-v
  a%=n
 return v if n==1 else 0
r,p,q=9473,41,167892661
for z in (r,p,q):assert proved_prime(z)
Sr=sum(r**i for i in range(6)); Fp=p*p+p+1;Fq=q*q+q+1
factors={2:1,3:3,7:1,13:1,19:1,1579:1,1723:1,51907:1,29909419:1,9395981928517861:1}
for l in factors:assert proved_prime(l)
V=r**5*p*p*q*q;S=Sr*Fp*Fq
assert prod(l**e for l,e in factors.items())==S
assert Sr==2*3**2*7*13*19*1579*51907*29909419
assert Fp==1723 and Fq==3*9395981928517861
assert gcd(V,S)==1 and (V%8064,S%89,S%97)==(5513,28,82)
assert all(jacobi(8633*r,l)==1 for l in factors if l!=2)
R=8633*V-8064*S-1
assert R==1325309359612080984159667888866222622664064
assert V==3614671416887926729001040659038464061193
assert S==3705375617854835127394136423687107839486
print('V:',V,'sigma(V):',S)
print('sigma factors:',factors,'odd-output characters: all +1')
print('V mod 8064, sigma mod 89,97:',V%8064,S%89,S%97,'gcd:',gcd(V,S))
print('exact residual:',R,'Lucas nodes:',len(cert))
