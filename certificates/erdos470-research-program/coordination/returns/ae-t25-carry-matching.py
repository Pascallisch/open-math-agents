#!/usr/bin/env python3
"""Thing 2: exact excess, matching and carry certificates at fixed integers."""
from math import prod,isqrt
from itertools import product

def factors_divisors(f):
 return sorted(prod(p**b for (p,a),b in zip(f,e)) for e in product(*(range(a+1) for p,a in f)))

def attainable(coins):
 sums={0}
 for d in coins:sums|={x+d for x in sums}
 return sums

def grouped(groups,E):
 # Exactly zero or one coin per named group.
 reach={0}
 for g in groups:
  reach={x+y for x in reach for y in (0,*g) if x+y<=E}
 return E in reach

def check(f,p,E,w,expected,expected_path):
 assert all(q>1 and all(q%d for d in range(2,isqrt(q)+1)) for q,a in f)
 N=prod(q**a for q,a in f); a=dict(f)[p]
 D=factors_divisors(f);assert sum(D)-2*N==E and E>0
 for q,_ in f:
  nf=[(r,b-(r==q)) for r,b in f]
  assert sum(factors_divisors(nf))<2*N//q
 M=N//p**a; S=factors_divisors([(q,b) for q,b in f if q!=p])
 assert a+1<=len(S)
 assert len(w)==len(set(w)) and sum(w)==E and all(0<x<N and N%x==0 for x in w)
 rows=[[d*p**j for d in S if d*p**j<N and d*p**j<=E] for j in range(a+1)]
 cols=[[d*p**j for j in range(a+1) if d*p**j<N and d*p**j<=E] for d in S]
 assert (grouped(rows,E),grouped(cols,E))==expected
 B=[sum(x for x in w if x in row)//p**j for j,row in enumerate(rows)]
 A=sum(S); d=2*M-A
 assert d>0
 path=[0]
 for j in range(a):
  n=path[-1]+A-B[j]
  assert n%p==0
  path.append(n//p)
 assert path[-1]==d+B[a] and len(set(path))==len(path)
 assert path==expected_path
 all_sums=attainable(S); terminal={d+x for x in attainable(S[:-1])}
 R={0}; accepting=[]
 for n in range(a+1):
  accepting.append(sorted(R&terminal))
  R={(u+c)//p for u in R for c in all_sums if (u+c)%p==0}
 assert all(not s for s in accepting[:-1]) and accepting[-1]
 print(dict(N=N,p=p,a=a,M=M,tau=len(S),E=E,row=expected[0],column=expected[1],coins=w,path=path,accepting=accepting))
 return N,E,rows

n,e,rows=check([(3,5),(5,2),(13,1)],3,26,[1,25],(False,True),[0,136,190,208,214,216])
assert n==78975 and rows==[[1,5,13,25],[3,15],[9],[],[],[]]
active=sum(rows,[])
reps=[]
for mask in range(1<<len(active)):
 w=sorted(active[i] for i in range(len(active)) if mask>>i&1)
 if sum(w)==e:reps.append(w)
assert sorted(reps)==[[1,3,9,13],[1,25]]
check([(3,2),(5,1),(7,1),(59,1)],3,270,[9,21,63,177],(False,False),[0,960,1258])
