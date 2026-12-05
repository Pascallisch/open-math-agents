"""Lemma 7 check: raising p in a good core n=m p^k keeps P good if p^{k+1} Delta(P(m)) <= s_n-2F+1;
uniform in k it suffices that p*Delta(P(m)) <= s_m + (sigma(m)-2F+1)/p (F=92 bound used).
Delta(P(m)) = max_j (x_j - sum_{i<j} x_i) over sorted proper divisors x_j of m (exact gap formula)."""
from math import prod
from itertools import product
def divs_f(f):
    ds=[1]
    for p,a in f:ds=[d*p**i for d in ds for i in range(a+1)]
    return sorted(ds)
def Delta(ds):
    pre=0;best=0
    for x in ds:
        best=max(best,x-pre);pre+=x
    return best
P=[5,7,89,97];F=92
worst={}
for ex in product(range(0,7),repeat=4):
    for i,p in enumerate(P):
        if ex[i]!=0:continue
        if sum(1 for j in range(4) if j!=i and ex[j]==0):continue   # m contains the other three primes
        f=[(3,1)]+[(P[j],ex[j]) for j in range(4) if j!=i]
        m=prod(q**a for q,a in f);ds=divs_f(f);S=sum(ds);s=S-m
        dl=Delta(ds[:-1])
        ok=p*dl*p<=p*s+(S-2*F+1)
        w=worst.get(p,(0,None,True));worst[p]=(max(w[0],dl),ex if dl>w[0] else w[1],w[2] and ok)
for p in P:print('raise',p,': max Delta(P(m)) over m=3*others^(1..6) =',worst[p][0],'at',worst[p][1],' condition holds for all:',worst[p][2])
