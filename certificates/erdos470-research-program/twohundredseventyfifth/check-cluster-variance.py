"""Exact polynomial and real divisor-sum controls for the cluster remainder."""
from itertools import product
from math import prod,comb
from random import Random
from collections import Counter
import sympy as sy

x=sy.symbols('x')
def cdata(ts,es):
    k=len(es)
    n2=sum(e>=2 for e in es)
    n3=sum(e>=3 for e in es)
    ui=[t-int(e>=2) for t,e in zip(ts,es)]
    c2=n2-sum(ts)+comb(k,2)
    D=sum((a-b)**2 for i,a in enumerate(ui) for b in ui[i+1:])-k*(n2-n3)-k*k*(k*k-1)//12
    return k,c2,D

rng=Random(470)
counts=Counter()
cases=[((0,t),es) for t in range(2,20,2) for es in product(range(1,6),repeat=2)]
for k in range(3,9):
    for _ in range(22):
        ts=(0,*sorted(rng.sample(range(2,80,2),k-1)))
        es=tuple(rng.randrange(1,6) for _ in range(k))
        cases.append((ts,es))
    for flags in product((1,2),repeat=k):
        assert cdata(tuple(range(0,2*k,2)),flags)[2]>0
for ts,es in cases:
    k,c2,D=cdata(ts,es)
    L=prod(sy.Poly((x+t)**e,x) for t,e in zip(ts,es))
    F=prod(sy.Poly(sum((x+t)**j for j in range(e+1)),x) for t,e in zip(ts,es))
    G=F-L
    J=k*k*L-sy.Poly(k*x-c2,x)*G
    B=sum(es)
    assert G.degree()==B-1 and G.LC()==k
    assert J.degree()<=B-2 and J.nth(B-2)==-D
    if not D:
        assert k==2 and es[0]==1 and es[1]>=3 and ts[1]==2
        assert sy.expand(J.as_expr()-2*x)==0
    if es==(1,1):
        assert J.degree()==0 and J.nth(0)==1-ts[1]**2
    counts[k]+=1

def sigma(n):
    return sy.divisor_sigma(n)
A=105;S=int(sigma(A));d=2*A-S
for ps,es in [((11,13),(1,4)),((11,13),(2,2)),((11,13,17),(1,2,3)),((11,13,17,19),(1,1,1,1)),((11,13),(1,1))]:
    N=A*prod(p**e for p,e in zip(ps,es))
    q=ps[0]
    L=N//A;G=prod(sum(p**j for j in range(e+1)) for p,e in zip(ps,es))-L
    E=int(sigma(N))-2*N
    k,c2,_=cdata(tuple(p-q for p in ps),es)
    J=k*k*L-(k*q-c2)*G
    assert S*G==d*L+E and (d*J+k*k*E)%G==0
print('Exact variance and remainder controls by marked rank:',dict(counts))
print('Five actual odd abundant/deficient divisor-sum constructions checked.')
