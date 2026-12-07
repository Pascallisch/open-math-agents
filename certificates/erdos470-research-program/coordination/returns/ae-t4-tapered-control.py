#!/usr/bin/env python3
"""Thing 2: exact incomplete-row control for the tapered bound and reflection."""
from math import prod
def D(K):return [d for d in range(1,K+1) if K%d==0]
def A(ds):
    S={0}
    for d in ds:S|={v+d for v in S}
    return S
def runs(S):
    r=[]
    for x in sorted(S):
        if x-1 in S:continue
        y=x
        while y+1 in S:y+=1
        r.append((x,y))
    return r
K=35; x,y,h=3,23,17; N=K*x*y*h; E=sum(D(N))-2*N
assert (N,E)==(41055,834)
assert all(sum(D(N//p))<2*(N//p) for p in [3,5,7,17,23])
R=A(D(K)); assert R=={0,1,5,6,7,8,12,13,35,36,40,41,42,43,47,48}
W=x+y; U=7
J={k:{b for b in range(1,U+1) if E-k*h-b*W in R} for k in R}
assert {k:s for k,s in J.items() if s}=={36:{7},41:{5},42:{3}}
C=set().union(*J.values())
m,t=5,7; Q=G=0
for a in D(t):
    ds=[d for d in D(m) if a*d<=U]
    g=max(d-sum(ds[:i]) for i,d in enumerate(ds))
    G=max(G,a*g-Q); Q+=a*sum(ds)
F=C|{Q-c for c in C}
assert Q==13 and G==4 and C=={3,5,7} and F=={3,5,6,7,8,10}
assert max(y-x+1 for x,y in runs(C))==1
assert max(y-x+1 for x,y in runs(F))==G
assert max(b-a for a,b in zip(sorted(A([1,5,7])),sorted(A([1,5,7]))[1:]))==G
coins=[x*5,y*5,h*1,h*5,h*35,7]
assert len(coins)==len(set(coins)) and sum(coins)==E and all(d<N and N%d==0 for d in coins)
print('N,E',N,E,'C',sorted(C),'Q,G',Q,G,'F',sorted(F),'coins',sorted(coins))
