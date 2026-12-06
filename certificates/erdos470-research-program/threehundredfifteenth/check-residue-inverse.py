"""Literal circular gaps, inverse-list necessity and one actual excess subset."""
from fractions import Fraction
from math import gcd, ceil, isqrt

states=failures=composite=0
for u in range(2,57):
    units=[q for q in range(1,u) if gcd(q,u)==1]
    for K in range(1,u):
        L=Fraction(u,K+1)
        gaps={}
        least={}
        for q in units:
            points=sorted((i*q)%u for i in range(K+1))
            gaps[q]=max(b-a for a,b in zip(points,points[1:]+[points[0]+u]))
            least[q]=next(m for m in range(1,K+1)
                          if min(m*q%u,(-m*q)%u)<=L)
        for B in range(u):
            if B+1<=L:continue
            J=min(K,ceil(u/(B+1-L))-1)
            bad=[q for q in units if gaps[q]>B+1]
            assert all(least[q]<=J for q in bad)
            assert len(bad)<=2*int(L)*J
            states+=len(units)
            failures+=len(bad)
            if any(u%t==0 for t in range(2,isqrt(u)+1)):
                composite+=len(bad)

print(states, "literal unit gap instances;", failures, "failures;",composite,"failures at composite modulus")

H=105; u=67; q=149; B=51; g=18; Q=90
N=H*13*u*q
E=4*6*8*14*68*150-2*N
K=((u+1)*B+1)//(2*Q)-1
F=[149745,1937,65]
G=E-sum(F)-(1+u+q)*g
assert E==164010 and K==18 and G==8357
assert q*K<=G<=(1+u+q)*B-q*K
assert min(q%u,(-q)%u)>3
divs=[i for i in range(1,H) if H%i==0]
rep={0:[]}
for a in divs:
    for s,target in list(rep.items()): rep.setdefault(s+a,target+[a])
for y in range(B+1):
    x,z=divmod(G-q*y,u)
    if 0<=x<=B and 0<=z<=B:
        selected=F+rep[g+z]+[a*u for a in rep[g+x]]+[a*q for a in rep[g+y]]
        assert all(a<N and N%a==0 for a in selected)
        assert len(selected)==len(set(selected)) and sum(selected)==E
        print((x,y,z),sorted(selected))
        break
else:
    raise AssertionError("the literal rows did not find the excess")
