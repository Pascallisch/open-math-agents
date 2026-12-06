"""Exact independent parity/saturation core floors, no floating-point cuts."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import isqrt, prod
from itertools import combinations_with_replacement
import json

CAP=100_000
z=bytearray(b'\1')*CAP
z[:2]=b'\0\0'
for p in range(2,isqrt(CAP-1)+1):
    if z[p]:
        k=(CAP-1-p*p)//p+1
        z[p*p:CAP:p]=b'\0'*k
P=[p for p in range(7,CAP,2) if z[p]]
A=[p for p in P if p%24==13]
B=[p for p in P if p%24==1]
GROUP={r:[p for p in P if p%3==1 and p%8==r] for r in (1,3,5,7)}
COMB5=[rs for rs in combinations_with_replacement(GROUP,3) if prod(rs)%8==5]
REPORT=2159187764674536837241
goal=7*10**47
Nmin=13*37*73
@lru_cache(maxsize=130_000)
def remaining(i,room):
    num=den=1
    for k in range(i,len(P)):
        q=P[k]
        if room<q:break
        room//=q
        num*=q
        den*=q-1
    return num,den

def solve(L,kind,allowpar,scale=F(1)):
    @lru_cache(maxsize=80_000)
    def needed(m):
        if kind=='powered5':
            groups={}
            for r,G in GROUP.items():
                a=[]
                for p in G:
                    if m%p:a.append(p)
                    if len(a)==3:break
                assert len(a)==3
                groups[r]=a
            variants=[]
            for rs in COMB5:
                ix={r:0 for r in GROUP}
                num=den=1
                for r in rs:
                    p=groups[r][ix[r]]
                    ix[r]+=1
                    num*=p;den*=p-1
                variants.append(F(num,den))
            return 2*scale/max(variants)
        a=[];b=[]
        for p in A:
            if m%p:a.append(p)
            if len(a)==2:break
        for p in B:
            if m%p:b.append(p)
            if len(b)==3:break
        assert len(a)==2 and len(b)==3
        if kind=='singleton':
            f=lambda p:F(p+1,p)
        else:
            f=lambda p:F(p,p-1)
        return 2*scale / max(f(a[0])*f(a[1])*f(b[0]),f(b[0])*f(b[1])*f(b[2]))

    count=0; admissible=[]
    def go(i,m,I,parity):
        nonlocal count
        count+=1
        if I>=2:return
        need=needed(m)
        if I>need and (allowpar or parity==0):admissible.append(m)
        if i==len(P):return
        room=L//m
        for k in range(i,len(P)):
            p=P[k]
            if p>room:break
            u,v=remaining(k,room)
            if I.numerator*u*need.denominator<=need.numerator*v*I.denominator:
                break
            pe=p;a=1
            while pe<=room:
                if p%3!=1 or a%3!=1:
                    J=I*F(p*pe*pe-1,(p-1)*pe*pe)
                    if J<2:go(k+1,m*pe,J,parity^(p%3==1 and a%3==2))
                pe*=p;a+=1
    go(0,1,F(1),0)
    admissible.sort()
    print(json.dumps(dict(kind=kind,L=L,parity=not allowpar,scale=str(scale),states=count,hits=len(admissible),
                          first=admissible[:8],digest=sha256((','.join(map(str,admissible))).encode()).hexdigest())),flush=True)
    return admissible

if __name__=='__main__':
    import sys
    kind=sys.argv[1]
    if kind=='singleton':
        floorN=isqrt(goal//Nmin)
        # Test the entire possible size window and handle large core primes separately.
        clean=solve(floorN,kind,False)
        assert clean and clean[0]==REPORT
        assert solve(floorN//CAP,kind,True,F(CAP-1,CAP)**4)==[]
        for m in clean:
            # When p=13 is unavailable, 37 and 61 are the two smallest 13 mod 24.
            bound=37*61*73 if m%13==0 else Nmin
            assert m*m*bound>goal
    else:
        assert kind in ('powered','powered5')
        # Main exact frontier for arbitrary odd heights, no parity-only assumption.
        L=int(sys.argv[2]) if len(sys.argv)>2 else REPORT
        clean=solve(L,kind,True)
        assert L<CAP**5
        assert solve(L//CAP,kind,True,F(CAP-1,CAP)**4)==[]
