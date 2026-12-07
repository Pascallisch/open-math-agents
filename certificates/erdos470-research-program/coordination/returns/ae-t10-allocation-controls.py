#!/usr/bin/env python3
"""Thing 2: exact finite checks of the independent valuation-allocation proof."""
import itertools
from math import gcd,prod
def phi(p,a):return sum(p**i for i in range(a+1))
def prime(p):return p>=2 and all(p%d for d in range(2,int(p**0.5)+1))
count=repeated=zeros=0
for q in [83,89,101]:
 P=[p for p in range(q,2*q+1) if prime(p)]
 for t in range(1,5):
  for R0 in itertools.combinations(P,t):
   for a in itertools.product([2,4],repeat=t):
    S=[phi(p,e) for p,e in zip(R0,a)]
    R=prod(p**e for p,e in zip(R0,a))
    B=R//gcd(R,prod(S))
    edges=[[] for _ in S]
    incoming=[0]*t
    for j,p in enumerate(R0):
     for i in range(t):
      while incoming[j]<a[j] and S[i]%p==0:
       S[i]//=p;edges[i].append(j);incoming[j]+=1
    delta=[a[i]-len(edges[i]) for i in range(t)]
    loss=[a[i]-incoming[i] for i in range(t)]
    d=sum(delta)
    assert d==sum(loss) and B==prod(p**e for p,e in zip(R0,loss))
    assert all(v>=0 for v in delta+loss)
    assert prod(S)*R==B*prod(phi(p,e) for p,e in zip(R0,a))
    C2=sum(k>1 and e==2 for k,e in zip(S,a));C4=sum(k>1 and e==4 for k,e in zip(S,a))
    assert 4*t<=24*C2+52*C4+3*d
    assert t<=41*d and R<=B**192
    repeated+=any(len(set(row))<len(row) for row in edges)
    zeros+=0 in incoming
    count+=1
print('actual tails',count,'with repeated edge',repeated,'with zero indegree',zeros)
