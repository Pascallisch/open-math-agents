#!/usr/bin/env python3
"""Exact integer and recursive Lucas check of a two-odd E14 local control."""
import json
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
cert=json.loads(Path(__file__).with_name('e14-two-odd-crt-lucas.json').read_text())
@lru_cache(None)
def prime(n):
 if n==2:return True
 assert n>2 and n%2 and str(n) in cert
 row=cert[str(n)];fs={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in fs.items())==n-1 and all(prime(p) for p in fs)
 assert pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in fs)
 return True
q=811;r=2480015735930564111886690721368313;L=112727987996843823267576850971287
out={2:6,7:1,11:2,13:1,29:1,31:2,41:1,617:1,2801:1,8011:1,262321:1,L:1}
assert all(prime(p) for p in (3,5,7,89,97,q,r,*out))
assert r+1==2*11*L and q%24==19 and q%7==6 and q%3==r%3==1
assert (q+1)%7==0 and (q+1)%49!=0
A=5**2*7**4*89**2*97**4
S=sum(5**i for i in range(3))*sum(7**i for i in range(5))*sum(89**i for i in range(3))*sum(97**i for i in range(5))
Q=sum(q**i for i in range(4));N=3*A*q**3*r;SN=4*S*Q*(r+1);E=SN-2*N
assert prod(l**e for l,e in out.items())==SN
assert gcd(N,SN)==7 and N%11 and N%13
assert all(pow((-21*q*r)%l,(l-1)//2,l)==1 for l in out if l not in (2,7))
assert all(E%m==14%m for m in (256,7**5,5,89,97,11,13,29,31,41,617,2801,8011,262321))
b=31306284399315728283755051309113;m=54415765589583297413398570445760
assert r==b+45*m
assert E==-4436376382734914123668833307647119816209273414332483674866
print('q,r:',q,r,'r+1=2*11*',L)
print('gcd(N,sigmaN):',gcd(N,SN),'v7(sigmaN):1; all non-2/7 output signs +1')
print('N:',N,'sigmaN:',SN,'exact excess:',E,'Lucas nodes:',len(cert))
