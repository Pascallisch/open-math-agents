"""Test positive local realizability for two twin-prime seeds by group enumeration."""
from math import gcd,isqrt
from itertools import product

SEEDS=[(1471,269886901),(2251,1914612061)]
def certificate(r,p,m,ell):
    B=3**6*13*r**4*p**2
    S=1093*14*sum(r**j for j in range(5))*(p*p+p+1)
    # A solution in the unit block subgroup can always be realized by distinct
    # prime inputs using Dirichlet; exceptional failures are reported separately.
    H={(1,1)}
    for x in range(1,m):
        if gcd(x,m)>1 or ell==13 and x%13==1:continue
        u=pow(x,12,m)
        v=sum(pow(x,j,m) for j in range(13))%m
        if gcd(v,m)>1 or (u,v) in H:continue
        old=list(H)
        a,b=u,v
        while (a,b) not in H:
            for c,d in old:H.add((a*c%m,b*d%m))
            a=a*u%m
            b=b*v%m
    for u,v in H:
        A=B*u
        if (S*v-2*A+24)%m:continue
        if ell>3 and ((A-15)%ell==0 or (A-3)%ell==0):continue
        return True
    return False
for r,p in SEEDS:
    trials=[]
    for ell in range(2,200):
        if any(ell%d==0 for d in range(2,isqrt(ell)+1)):continue
        m=ell
        while m<=600:
            trials.append((m,certificate(r,p,m,ell)))
            m*=ell
    bad=[m for m,ok in trials if not ok]
    print((r,p),len(trials),'unit subgroup misses',bad)
