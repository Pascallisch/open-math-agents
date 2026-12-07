#!/usr/bin/env python3
"""Thing 2: literal same-excess affordability/attainment countercontrol."""
from itertools import combinations
from math import gcd
N=7245; K=9; E=486
def D(x):return [d for d in range(1,x+1) if x%d==0]
def S(D):
 A={0}
 for d in D:A|={s+d for s in A}
 return A
assert sum(D(N))-2*N==E and all(sum(D(N//p))<2*(N//p) for p in [3,5,7,23])
assert sum(D(K))*(1+5+7+23)==468<E
A=S(D(K));assert A=={0,1,3,4,9,10,12,13}
for x,y in combinations([5,7,23],2):
 f=x+y
 for h in [35,115,161]:
  affordable=[d for d in D(K) if h*d+f<=E]
  assert affordable
  cand={k: sorted({(E-h*k-j)//f for j in A if (E-h*k-j)%f==0 and 0<(E-h*k-j)//f<=13}) for k in affordable}
  assert all(not set(v)&A for v in cand.values())
  print(f,h,cand)
coins=[1,9,15,35,45,69,105,207]
assert sum(coins)==E and len(set(coins))==len(coins) and all(d<N and N%d==0 for d in coins)
print('positive two-coin mixed reserve:',coins,'sum:',E)
