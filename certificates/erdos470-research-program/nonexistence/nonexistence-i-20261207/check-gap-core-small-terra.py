"""Exact bounded control only: odd P<=3000 for the general gap schema."""
from math import gcd,isqrt

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def divisors(n):
    low=[]; high=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            low.append(d)
            if d*d!=n: high.append(n//d)
    return low+high[::-1]

survivors=[]
for P in range(1,3001,2):
    ds=divisors(P); S=sum(ds); d=2*P-S
    if d<=0: continue
    bits=1
    for x in ds: bits|=bits<<x
    previous=None
    for beta in range(S+1):
        if not bits>>beta&1: continue
        if previous is not None and beta-previous==d:
            alpha=previous
            for delta in range(2,(S-alpha-1)//beta+1):
                if (S+delta)%d: continue
                q=(S+delta)//d
                if q<=beta or gcd(P,q)>1 or not prime(q): continue
                r,v=divmod(q*(S-alpha),delta)
                if r>beta*q and v>0:
                    survivors.append((P,alpha,beta,q,delta,r,v))
        previous=beta
assert survivors==[]
print('PASS: no candidate q for odd 1<=P<=3000; r primality not imposed')
