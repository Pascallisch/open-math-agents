"""Canonical order-four contributions for square inputs with an eighth-power cofactor."""
from collections import Counter
from math import gcd,prod
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from sympy import factorint,primerange,sqrt_mod,kronecker_symbol

@lru_cache(None)
def signed_type(p,r):
    a,b,c=p,2*r,(r*r+14)//p
    while True:
        k=(a-b)//(2*a); c,b=c+b*k+a*k*k,b+2*a*k
        if a<=c:break
        a,b,c=c,-b,a
    assert b*b-4*a*c==-56
    if a==1:return 0
    if a==2:return 2
    assert a==3 and abs(b)==2
    return 1 if b==2 else 3

def labels(S,w,s=1):
    free={0};fixed=0;labels=[]
    for q,e in S.items():
        q=int(q);e=int(e)
        if gcd(14*w*s,q)>1 or kronecker_symbol(-14,q)!=1:return None
        r=int(sqrt_mod(-14,q));j=signed_type(q,r)
        free={(y+sign*e*j)%4 for y in free for sign in (-1,1)}
        candidates=set()
        for z in [r,q-r]:
            if pow((-s*z*pow(2*w,-1,q))%q,(q-1)//gcd(4,q-1),q)==1:
                candidates.add(signed_type(q,z))
        if not candidates:return None
        assert len(candidates)==1
        a=candidates.pop();fixed=(fixed+a*e)%4;labels.append((q,e,a))
    return tuple(sorted(free)),fixed,sorted(labels)

if __name__=='__main__':
    rows=[]
    for p in primerange(3,400):
        if p==7:continue
        for a in ([2,4,6,8,10,12,14,16] if p<110 else [2,4]):
            sig=(p**(a+1)-1)//(p-1);f=dict(factorint(sig))
            rows.append((p,a,sig,f))
    found={}
    for r in (1,2,3):
        for A in combinations(rows,r):
            ps=[p for p,a,si,f in A]
            if len(set(ps))!=len(ps):continue
            w=prod(p**(a//2) for p,a,si,f in A);S=prod(t[2] for t in A)
            if gcd(14*w,S)>1:continue
            f=Counter()
            for *_ ,ff in A:f.update(ff)
            # Mod 56 is the complete ramified square condition for a fixed shape
            # when testing this individual input at s=1; enforce it for these controls.
            if (S-2*w*w-7)%56:continue
            lab=labels(f,w)
            if lab is None:continue
            free,fixed,ls=lab
            if free!=(0,2):continue
            if fixed not in found:
                found[fixed]={'V':w*w,'inputs':[(p,a) for p,a,si,f in A],'outputs':ls,'unoriented':free,'fixed':fixed}
                print(found[fixed],flush=True)
            if len(found)==2:break
        if len(found)==2:break
