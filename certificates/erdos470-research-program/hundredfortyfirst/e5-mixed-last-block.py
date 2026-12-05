#!/usr/bin/env python3
from math import gcd
from sympy import isprime,factorint,legendre_symbol
P=[(23,4),(43,4),(67,4),(79,4),(83,2),(89,2),(101,2),(103,4),(107,4),(127,4),(131,2),(139,4)]
Z=21609;S0=36413
assert Z==3**2*7**4 and S0==(1+3+9)*sum(7**j for j in range(5))
blocks=[]; fullT=Z; fullS=S0
for p,a in P:
 assert isprime(p) and p>7
 f=sum(p**j for j in range(a+1)); blocks.append((p,a,p**a,f))
 fullT*=p**a;fullS*=f
for ell in factorint(fullS):
 assert ell!=5 and ell!=2 and legendre_symbol((-10)%ell,ell)==1
assert fullS<2*fullT and gcd(fullT,fullS)==1
counts=[0]*4; survivors=[]
for mask in range(1<<len(P)):
 T=Z;S=S0
 for i,(p,a,powp,f) in enumerate(blocks):
  if mask>>i&1:T*=powp;S*=f
 d=2*T-S;assert d>0
 q=S//d+1
 if q<=7 or not isprime(q) or T%q==0:continue
 counts[0]+=1
 if (S-5)%q:continue
 counts[1]+=1
 if (S-5+5*q)%(q*q):continue
 counts[2]+=1
 e1=S-d*q
 assert e1<0
 e2=q*e1+S
 assert e2>5
 survivors.append((mask,q,e2));counts[3]+=1
assert counts==[923,35,2,2]
assert [(x,y) for x,y,z in survivors]==[(1146,11),(2191,17)]
print('cores:',1<<len(P),'fresh prime candidates, q, q², excluded:',counts)
for row in survivors:print('mask, q, first positive excess:',row)
print('full-core ratio deficiency:',float((2*fullT-fullS)/(2*fullT)),'full-core q:',fullS//(2*fullT-fullS)+1)
