"""Independent literal divisor-sum shell; outside-table bases have exponent one."""
from math import gcd,isqrt
from itertools import product
def factors(n):
    K=[];p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:K.append((p,e))
        p+=1 if p==2 else 2
    return K+([(n,1)] if n>1 else [])
def pairs(A,S,E):
    D=2*A-S
    assert D>0
    R=2*A*S-D*E
    if R<=0:return []
    ff=factors(R)
    ds=[1]
    for p,e in ff:ds=[a*p**j for a in ds for j in range(e+1)]
    ret=[]
    for u in ds:
        if u*u>=R:continue
        v=R//u
        p,k=divmod(S+u,D);q,l=divmod(S+v,D)
        if k or l:continue
        assert p<q and S*(p+1)*(q+1)-2*A*p*q==E
        ret.append((p,q))
    return ret
assert (19,23) in pairs(525,992,17310)
for B,P,allow5 in ((50_000_000,300,True),(10**18,10**6,False),(10**19,2*10**6,False)):
    assert 3*P**3>B and P**4>B
    L=B//(P*P)
    S=[0]*(L//2+1)
    for d in range(1,L+1,2):
        for n in range(d,L+1,2*d):S[n//2]+=d
    visits=0; box=[]; found=[]
    for A in range(3,L+1,6):
        if not allow5 and A%5==0:continue
        # At this cap all A primes are below P, or checking extras only enlarges.
        s=S[A//2]
        visits+=1
        if s>=2*A or 3%gcd(s,A) or s*P**2<=2*A*(P-1)**2:continue
        box.append((A,s))
        for p,q in pairs(A,s,6):
            if p>=P and q%2 and p%2 and A*p*q<=B:found.append((A,p,q))
    assert not found
    print('B=',B,'table cut',P,'allowed cores checked',visits,'surviving cores',box)
