#!/usr/bin/env python3
"""Verify a movable-k square identity control; no external dependencies."""
import json
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
cert=json.loads(Path(__file__).with_name('m6-square-k-lucas.json').read_text())
@lru_cache(None)
def prime(n):
 if n==2:return True
 assert n>2 and n%2 and str(n) in cert
 row=cert[str(n)];fs={int(p):e for p,e in row['factors'].items()};a=row['witness']
 assert prod(p**e for p,e in fs.items())==n-1
 assert all(prime(p) for p in fs)
 assert pow(a,n-1,n)==1
 assert all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in fs)
 return True
r=9473;A=8633;B=8064;z0=1033946410274544101;t=2020
factors=(41,383,9814206391955116427)
assert all(prime(p) for p in (r,*factors,147073))
R=sum(r**j for j in range(6));assert R==76292796547752930054
assert (A*z0*z0-r)%R==0
k0=(A*z0*z0-r)//R;z=z0+t*R
k=k0+2*A*z0*t+A*R*t*t
assert z==prod(factors)==154112482972871193253181
assert k==2687533223080566010075325906560
assert A*z*z==r+k*R and k%16128==16000
num=r-1+k*r**5
assert num%B==0
required=num//B
actual=prod(p*p+p+1 for p in factors)
assert actual==24407798120235118441187213983234592872402929703
assert required==25423831943220600349696551889620060940343023993
assert (actual-required)%30==0 and (actual-required)%7==2
V=r**5*z*z;sig=R*actual
assert gcd(z,906465*r)==1 and gcd(V,sig)==1 and V%8064==5513
assert 14632*r**5<A*z*z
ell=383**2+383+1
assert ell==147073 and pow((A*r)%ell,(ell-1)//2,ell)==ell-1
print('z',z,'k',k,'actual sigma(Z²)',actual,'required',required)
print('difference',actual-required,'difference mod 30,7',(actual-required)%30,(actual-required)%7)
print('V mod 8064',V%8064,'gcd(V,sigma(V))',gcd(V,sig),'inert output',ell)
print('Lucas nodes',len(cert))
