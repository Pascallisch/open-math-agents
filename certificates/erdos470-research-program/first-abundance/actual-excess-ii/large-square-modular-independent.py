#!/usr/bin/env python3
"""Independent local (y,z) sieve; exact bounded integer operations."""
from math import gcd,isqrt,prod
import numpy as np
F=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
V=prod(p**a for p,a in F)
SV=prod(sum(p**j for j in range(a+1)) for p,a in F)
x=88494327859513;U=100088415978312721
primes=[p for p in range(2,318) if all(p%d for d in range(2,isqrt(p)+1))]

def local(H,A,E,C,M,l,far):
    d=2*H-A; out=set(); ml=M%l;cl=C%l
    for y in range(1,l):
        yy=y*y%l; slope=(d*yy-A*(y+1))%l; rhs=(A*(yy+y+1)-E)%l
        if slope:
            zz=[rhs*pow(slope,-1,l)%l]
        elif rhs:
            continue
        else:
            zz=range(l)
        for z in zz:
            if z==0:continue
            if far:
                value=(yy*z-cl)%l
                if ml:out.add(value*pow(ml,-1,l)%l)
                elif value==0:out.update(range(l))
            else:out.add(z)
    return sorted(out)

def filters(H,A,E,C,M,far):
    return [(l,local(H,A,E,C,M,l,far)) for l in primes]

def sieve(lo,hi,fs):
    if hi<lo:return []
    fs=sorted(fs,key=lambda v:(len(v[1])/v[0],v[0]))
    if not fs or any(not a for _,a in fs):return []
    wheel=1;good=np.array([0],dtype=np.int64);later=[]
    for l,allowed in fs:
        table=np.zeros(l,dtype=bool);table[allowed]=True
        if wheel*l<=1_000_000:
            cand=(good[:,None]+wheel*np.arange(l,dtype=np.int64)).ravel()
            good=cand[table[(cand+lo)%l]];wheel*=l
        else:later.append((l,table))
    width=hi-lo+1;out=[]
    for block in range((width+wheel-1)//wheel):
        off=block*wheel
        if off>=width:break
        ar=good+off;ar=ar[ar<width]
        for l,table in later:
            ar=ar[table[(ar+lo)%l]]
            if len(ar)==0:break
        out.extend(int(t)+lo for t in ar)
    return sorted(out)

assert sum(x**i for i in range(11))>2*V*50*U**5+x*942
cases=[]
for b in range(1,10):
    H=V*x**b;A=SV*sum(x**i for i in range(b+1));d=2*H-A
    gg=gcd(2*H,A)
    for E in (630,942):
        if E%gg:continue
        M=A//gg;C=(-E//gg*pow(2*H//gg,-1,M))%M
        if C<50*U**5:cases.append((b,E,H,A,d,C,M))
assert [(v[0],v[1]) for v in cases]==[(1,630),(1,942),(2,630)]
# Planted formal unit-pair control checks local-filter completeness, including l|M.
W=prod(primes); yy=W+1; zz=2*W+1
for b,_,H,A,d,_,M in cases:
    planted_E=A*(zz+1)*(yy*yy+yy+1)-2*H*zz*yy*yy
    gg=gcd(2*H,A); assert planted_E%gg==0
    planted_C=(-planted_E//gg*pow(2*H//gg,-1,M))%M
    planted_k=(yy*yy*zz-planted_C)//M
    assert planted_C+planted_k*M==yy*yy*zz
    for l in primes:
        assert zz%l in local(H,A,planted_E,planted_C,M,l,False)
        assert planted_k%l in local(H,A,planted_E,planted_C,M,l,True)
print('Planted unit-pair completeness checks passed for all three heights.',flush=True)
for b,E,H,A,d,C,M in cases:
    Z=2_000_000_000 if b==1 else 200_000
    T=(2*H)//d
    near=sieve(T+1,T+Z,filters(H,A,E,C,M,False))
    for z in near:
        # Rebuild the quadratic in y from d*y²*z=A(z+1)(y²+y+1)−E.
        a=d*z-A*(z+1);v=A*(z+1)
        disc=v*v+4*a*(v-E)
        assert disc>=0 and isqrt(disc)**2!=disc,(b,E,z)
    cap=(8*U**5-1)//(Z*Z);end=(cap-C)//M
    far=sieve(0,end,filters(H,A,E,C,M,True))
    print('b',b,'E',E,'near',Z,'local survivors',len(near),'non-square verified',len(near),'far indices',max(0,end+1),'local survivors',len(far),flush=True)
    assert not far
