#!/usr/bin/env python3
from math import prod,isqrt
f=[(3,2),(5,1),(11,1),(19,1),(113,1)]
assert all(all(p%q for q in range(2,isqrt(p)+1)) for p,a in f)
def sig(g):return prod(sum(p**j for j in range(a+1)) for p,a in g)
N=prod(p**a for p,a in f); E=sig(f)-2*N
assert (N,E)==(1062765,8550)
assert all(sig([(p,a-(p==r)) for p,a in f])<2*(N//r) for r,a in f)
K,x,y=171,5,113
C=[d for d in range(1,K+1) if K%d==0]
A={0}
for d in C:A|={n+d for n in A}
assert C==[1,3,9,19,57,171] and max(A)==260
h,k,a=55,9,228; R=E-h*k-x*a
assert a in A and k in A and R==6915
W={b:R-y*b for b in range(1,261) if 0<=R-y*b<=260}
assert W=={59:248,60:135,61:22}
assert {b for b in W if b in A}=={60,61}
assert {b for b,u in W.items() if u in A}=={59,61}
h=1243; ks=sorted(k for k in A if k>0 and h*k+x+y<=E)
assert ks==[1,3,4]
expected=[[(60,227),(61,109)],[(39,219),(40,101)],[(29,156),(30,38)]]
for k,pairs in zip(ks,expected):
 options=[(B,E-(x+y)*B-h*k) for B in range(1,261) if 0<=E-(x+y)*B-h*k<=260]
 assert options==pairs and all(u not in A for B,u in options)
for h,a,b,k,u,S in [
 (55,228,61,9,22,[3,19,495,285,855,113,339,6441]),
 (1243,58,60,1,237,[9,57,171,1243,5,285,339,6441])]:
 assert a!=b and {a,b,k,u}<=A and x*a+y*b+h*k+u==E
 assert len(S)==len(set(S)) and sum(S)==E and all(0<d<N and N%d==0 for d in S)
 print(h,a,b,k,u,S)
