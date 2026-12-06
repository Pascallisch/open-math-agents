"""Director's independent exact check of the Dot result; does not run incoming code."""
from array import array
from math import isqrt
from functools import cache

cap=502500
sums=array('I',[0])*(cap+1)
for r in range(1,cap+1,2):
    for H in range(r,cap+1,2*r):
        sums[H]+=r
@cache
def prime(q):
    return q>=3 and q%2 and all(q%d for d in range(3,isqrt(q)+1,2))
core_n=test=0
hits=[]
for H in range(1,cap+1,2):
    S=sums[H]
    d=2*H-S
    if not 0<d<=1000:
        continue
    core_n+=1
    for q in range(max(3,(2*H-(d+6)//4+d-1)//d),min(d+5,(2*H-1)//d)+1):
        if H%q==0 or not prime(q):
            continue
        a,Q=2,q*q
        while Q//q<=d+6:
            test+=1
            if S*((q*Q-1)//(q-1))==2*H*Q+6:
                hits.append((H,d,q,a,H*Q))
            a+=1
            Q*=q
assert (core_n,test,hits)==(863,72,[(357,138,5,2,8925)])
print(core_n,'cores,',test,'direct equation tests, equality',hits)
def val(x,p):
    assert x
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k
P=[p for p in range(3,100,2) if prime(p)]
c0=c1=0
for H in range(1,1002,2):
    S=sums[H]
    d=2*H-S
    if d<=0:continue
    for q in P[:9]:
        if H%q==0:continue
        for a in range(1,9):
            Q=q**a
            U=(Q-1)//(q-1)
            E=S*(Q+U)-2*H*Q
            if E<=0:continue
            for l in P:
                if E%l or H*q%l==0:continue
                k=val(d+E,l)
                assert k==val(U,l) and (2*H-q*d)%l
                assert (U+Q)%l
                if q%l==1:
                    assert val(a,l)==k and (a+1)%l
                else:
                    t=next(t for t in range(2,l) if pow(q,t,l)==1)
                    assert (a+1)%t
                    if k:
                        assert a%t==0 and k==val(q**t-1,l)+val(a//t,l)
                    else:
                        assert a%t
                c0+=1
                c1+=k>0
print(c0,'valuation checks,',c1,'positive shared valuation instances')
