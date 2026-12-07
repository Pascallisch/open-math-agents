#!/usr/bin/env python3
"""One exact primitive input, no numerical sweep."""
from math import prod
fs=[(3,2),(5,1),(7,1),(127,1),(577,1)]
ds=[1]
for p,a in fs:ds=[d*p**j for d in ds for j in range(a+1)]
N=prod(p**a for p,a in fs);sigma=sum(ds);E=sigma-2*N
p=3;H=N//9; HD=sorted(d for d in ds if H%d==0);sigmaH=sum(HD)
assert (N,E,H,sigmaH)==(23082885,246,2564765,3551232)
for q,a in fs:
 deficit=2*(N//q)-sum(d for d in ds if (N//q)%d==0)
 assert deficit>0
 print('prime',q,'maximal deletion deficiency',deficit)
Dp=2*(N//p)-sum(d for d in ds if (N//p)%d==0)
assert E==sigmaH-p*Dp and E<sigmaH
eligible=[d for d in HD if d<=E]; eligible3=[d for d in HD if p*d<=E]
assert eligible==[1,5,7,35,127] and eligible3==[1,5,7,35]
assert sum(eligible)+p*sum(eligible3)==319>E

def sums(xs):
 s={0}
 for x in xs:s|={x+y for y in s}
 return s
F=sums(eligible);G=sums(eligible3);K=E//p
X={j for j in range(K+1) if E-p*j in F}
Y={j for j in range(K+1) if j in G}
assert (len(X),len(Y),K)==(11,16,82) and not (X&Y)
w=[127,105,9,5]
assert sum(w)==E and len(w)==len(set(w)) and all(N%d==0 and d<N for d in w)
print('E',E,'sigma(H)',sigmaH,'affordable two-row mass',319)
print('X',sorted(X),'Y',sorted(Y),'intersection empty')
print('third-layer repair',w,'sum',sum(w))
