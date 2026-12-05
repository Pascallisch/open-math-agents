#!/usr/bin/env python3
from math import prod,isqrt

def divs(n):return [i for i in range(1,n+1) if n%i==0]
def sigma_fact(f):return prod(sum(p**i for i in range(a+1)) for p,a in f.items())
def check(N,f):
 S=sigma_fact(f);E=S-2*N;assert prod(p**a for p,a in f.items())==N and E>0
 deficiencies=[]
 for p,a in f.items():
  ff=dict(f);ff[p]-=1
  if ff[p]==0:del ff[p]
  d=2*(N//p)-sigma_fact(ff);assert d>0;deficiencies.append((p,d))
 P,p=min((p**a,p) for p,a in f.items());Q,q=max((p**a,p) for p,a in f.items());H=N//P
 ff=dict(f);del ff[p];s=sigma_fact(ff)-H
 assert p*s>(p-2)*H and E*Q<2*N
 if (p-2)*Q>=2*p*P:assert E<s
 return S,E,P,p,Q,q,H,s,deficiencies
N=22365;f={3:2,5:1,7:1,71:1};S,E,P,p,Q,q,H,s,ds=check(N,f)
assert (S,E,P,Q,H,s)==(44928,198,5,71,4473,3015) and Q>=12*P and 6*(s-E)>H
omit=[3,7,9,15,21,35,45,63]
assert sum(omit)==E and len(omit)==len(set(omit)) and all(N%x==0 and x<N for x in omit)
small=[d for d in divs(H) if d<=E]
assert small==[1,3,7,9,21,63,71] and sum(small)==175<E
print('primitive semiperfect control:',N,'E',E,'P',P,'Q',Q,'H',H,'s',s)
print('deletion deficiencies:',ds,'eligible H coins:',small,'sum',sum(small),'full omission:',omit)
N=342225;f={3:4,5:2,13:2};S,E,P,p,Q,q,H,s,ds=check(N,f)
assert (E,P,Q,H,s)==(1983,25,169,13689,8454)
for block in (81,169):
 h=N//block;ff={r:a for r,a in f.items() if r**a!=block};sp=sigma_fact(ff)-h
 assert sp<E<h
print('square control:',N,'E',E,'P',P,'Q',Q,'min-deletion s',s,'other two have central holes')
print('All exact checks passed.')
