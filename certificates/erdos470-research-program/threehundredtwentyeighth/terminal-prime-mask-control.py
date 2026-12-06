"""Literal unordered-pair and progression checks of the terminal mask theorem."""
from pathlib import Path
from math import isqrt,gcd
import json

p=[l for l in range(3,150,2) if all(l%d for d in range(3,isqrt(l)+1,2))]
controls=allowed=0
for ell in p:
    for c in range(1,ell):
        A=set()
        for a in range(2,ell):
            b=c*pow(a,-1,ell)%ell
            if b!=1:A.add((a-1)*(b-1)%ell)
        s=pow(c,(ell-1)//2,ell)==1
        assert len(A)==(ell-1 if s else ell-3)//2
        sq={a*a%ell for a in range(ell)}
        assert A=={R for R in range(1,ell) if ((c-1-R)**2-4*R)%ell in sq}
        controls+=1
classes=0
for i,line in enumerate(Path('early-crt-surviving-3e32.ndjson').open()):
    if i%883!=0:continue
    r=json.loads(line)
    if r['lane']!='first':continue
    x,w=169,2196
    M,S,m,C,k,d=map(int,(r['M'],r['S'],r['m'],r['C'],r['start'],r['step']))
    R=(w*k+39)//m
    L=(x*k+3)//C-R-1
    dR=w*d//m
    dW=x*d//C
    assert 2*M*R-S*(L+R+1)==6 and 2*M*dR==S*dW
    for ell in [5,7,13,r['p'],r['q'],r['r']]:
        assert M%ell==0 and S%ell and gcd(dR,ell)==1 and dW%ell==0
        c=(L+R+1)%ell
        assert c==(-6*pow(S,-1,ell))%ell
        for j in range(6):
            J=(R+dR*j)%ell
            assert (2*M*J-S*c-6)%ell==0
        classes+=1
    allowed+=1
print(controls,'literal nonzero target masks through modulus',p[-1],';',classes,'exact nondegenerate first-lane row classes on',allowed,'sample states')
