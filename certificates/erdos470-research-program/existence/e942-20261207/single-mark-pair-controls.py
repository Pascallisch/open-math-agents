"""Exact genuine-input checks of both ordered gaps, the six-term proof, and resonance."""
from itertools import combinations
from math import gcd


def sigma_power(p,h):
    return (p**(h+1)-1)//(p-1)


def val(n,p):
    assert n>0
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def check(a,b,c,p,q,e,f,T,sT):
    u,v=p**e,q**f
    su,sv=sigma_power(p,e),sigma_power(q,f)
    assert a*su*sv*sT==b*u*v*T+c and gcd(T,p*q)==1
    kp=p*a*sv*sT-b*(p-1)*v*T
    kq=q*a*su*sT-b*(q-1)*u*T
    assert b*(p-1)*v*T==(p*u-1)*kp-c*p*(p-1)
    assert b*(q-1)*u*T==(q*v-1)*kq-c*q*(q-1)
    left=(p*(q-1)*kp*u*u,-(q-1)*kp*u,-c*p*(p-1)*(q-1)*u)
    right=(-q*(p-1)*kq*v*v,(p-1)*kq*v,c*q*(p-1)*(q-1)*v)
    assert sum(left)==-sum(right)==b*(p-1)*(q-1)*u*v*T>0
    for side in (left,right):
        assert all(sum(subset) for i in range(1,4) for subset in combinations(side,i))
    res=kp*(q*v-1)==c*p*(p-1)
    if res:
        assert p*u>q*v
        assert f==val(c,q)-val(b,q)
        assert val(b,p)+val(q*v-1,p)==1+val(c,p)
    return kp,kq,res


for p,q,e,f,T,sT in ((3,5,2,3,49,57),(5,7,3,2,143,168),
                      (11,13,2,2,17**3,sigma_power(17,3)),(317,631,4,7,967*997,968*998)):
    n=p**e*q**f*T
    s=sigma_power(p,e)*sigma_power(q,f)*sT
    kp,kq,res=check(n+1,s,s,p,q,e,f,T,sT)
    print("induced slope, true factorization",p,e,q,f,"nonzero subsets verified")
# q=3, v=3, p=5, u=5 and T=7. sigma(105)=192, and 357*192=640*105+1344.
kp,kq,res=check(357,640,1344,5,3,1,1,7,8)
assert res and kp==3360
other=check(357,640,1344,3,5,1,1,7,8)
assert other==(kq,kp,False)
print("genuine ordered resonance N=105: (a,b,c)=(357,640,1344), single gaps",kp,kq,
      "reverse resonance",other[2])
