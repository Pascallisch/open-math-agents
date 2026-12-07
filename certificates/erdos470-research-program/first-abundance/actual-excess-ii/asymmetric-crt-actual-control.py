#!/usr/bin/env python3
"""Recheck one actual primitive no-supplier input and its four physical rows."""
from math import gcd,prod
K=225;p,q,r=17,19,277
core=(1,3,5,9,15,25,45,75,225)
S=sum(core);d=2*K-S;N=K*p*q*r
sig=S*(p+1)*(q+1)*(r+1);E=sig-2*N
assert (S,d,N,E)==(403,47,20130975,70290)
assert gcd(p*q*r,E)==1 and K%d!=0
for ell,a in ((3,2),(5,2),(p,1),(q,1),(r,1)):
 f=sum(ell**j for j in range(a+1));f1=sum(ell**j for j in range(a))
 assert sig//f*f1<2*(N//ell)
V={0}
for d0 in core:V|={v+d0 for v in V}
assert all(a in V for a in range(68,111))
assert 177 in V and 178 in V
A0=S*(1+p+q);c0=(A0-E)%p
L=A0-E+p*(q*177-110);U=A0-E+p*(q*178-68)
assert c0==7 and L<=0 and U>=S
c=(75,);a=(1,25,75);b=(3,5,9,15,25,45,75)
assert (sum(c),sum(a),sum(b))==(75,101,177)
assert sum(c)%p==c0
w=[d0 for d0 in core if d0 not in c]+[p*d0 for d0 in core if d0 not in a]+[q*d0 for d0 in core]+[p*q*d0 for d0 in b]
assert len(w)==len(set(w))==30 and all(0<d0<N and N%d0==0 for d0 in w) and sum(w)==E
print('N',N,'actual E',E,'gcd(exterior,E)',gcd(p*q*r,E),'actual core deficiency',d)
print('forced unit-omission residue',c0,'selected c',sum(c),'unclipped window',L,U)
print('30 distinct proper divisors',*w)
