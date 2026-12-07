#!/usr/bin/env python3
"""Thing 2: independent finite algebra controls, not prime-tail constructions."""
from fractions import Fraction as F
import random

def solve(E,b):
    n=len(b); M=[list(map(F,R))+[F(v)] for R,v in zip(E,b)]
    for i in range(n):
      j=next(j for j in range(i,n) if M[j][i]);M[i],M[j]=M[j],M[i]
      base=M[i][i];M[i]=[x/base for x in M[i]]
      for j in range(n):
       if j==i:continue
       base=M[j][i];M[j]=[x-base*y for x,y in zip(M[j],M[i])]
    return [x[-1] for x in M]

rng=random.Random(470)
count=0
for t in range(2,11):
  for r in range(40):
    # A decreasing cycle ensures a path to zero. Additional cycles
    # preserve balance; loops are only used as the auxiliary edge.
    edges=[(i,(i-1)%t) for i in range(t)]
    for _ in range(1+r%4):
      p=list(range(t));rng.shuffle(p)
      edges += list(zip(p,p[1:]+p[:1]))
    b=next(j for i,j in edges if i==0)
    if r%7==0: b=0;edges.append((0,0))
    L=[[0]*t for _ in range(t)]
    for i,j in edges:L[i][i]+=1;L[i][j]-=1
    assert all(sum(row)==0 for row in L) and all(sum(row[i] for row in L)==0 for i in range(t))
    gamma=[F(1)]+[F(rng.randrange(1,17),rng.randrange(1,19)) for _ in range(t-1)]
    delta=[F(0)]+solve([r[1:] for r in L[1:]],gamma[1:])
    energy=sum(c*d for c,d in zip(gamma,delta))
    assert energy==sum((delta[u]-delta[v])**2 for u,v in edges)/2
    G=sum(gamma); direct_second=sum(c*c+c*d for c,d in zip(gamma,delta))+sum(gamma[i]*gamma[j] for i in range(t) for j in range(i))
    assert direct_second==(G*G+sum(c*c for c in gamma))/2+energy
    brace=direct_second-delta[b]*G
    assert brace>=((G-delta[b])**2+sum(c*c for c in gamma))/2>0
    count+=1
R=(3*13*61)**2
S=(3*3+3+1)*(13*13+13+1)*(61*61+61+1)
assert F(S,R)==F(97,61)
print('exact balanced-graph positivity controls',count,'ranks 2 through 10; small ratio',F(S,R))
