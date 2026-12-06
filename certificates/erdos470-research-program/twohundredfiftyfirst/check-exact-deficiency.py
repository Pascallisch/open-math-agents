"""Exact repeated completions for E=6 and a targeted (finite) singleton check."""
from math import isqrt
from functools import cache
from array import array

@cache
def sigma(n):
    return sum(i+(n//i if i*i!=n else 0) for i in range(1,isqrt(n)+1) if n%i==0)

E,limit=6,1000
count=0
hits=[]
for q in range(3,limit+E,2):
    if any(q%d==0 for d in range(3,isqrt(q)+1,2)):
        continue
    prev,power,a=q+1,q*q,2
    while prev<=limit+E:
        full=prev+power
        for val in range(prev,limit+E+1,prev):
            delta=val-E
            if not 0<delta<=limit:
                continue
            k=val//prev
            twoH=k*full-E*q
            if twoH<=0 or twoH%4!=2:
                continue
            H=twoH//2
            if H%q==0:
                continue
            count+=1
            if sigma(H)!=twoH-delta:
                continue
            N=H*power
            assert N%2 and sigma(H)*full==sigma(N)==2*N+E
            hits.append((delta,H,q,a,N,N%5==0))
        prev=full
        power*=q
        a+=1
assert count==395 and hits==[(138,357,5,2,8925,True)]
print(count,"feasible reconstructed cofactor candidates; exact (delta,H,q,a,N,semiperfect):",hits)

ub=1_000_000
cap=5*ub+8
spf=array('I',[0])*(cap+1)
for p in range(3,isqrt(cap)+1,2):
    if spf[p]:
        continue
    for n in range(p*p,cap+1,2*p):
        if not spf[n]:
            spf[n]=p
def fast_sigma(n):
    s=1
    while n>1:
        r=spf[n] or n
        g=t=1
        while n%r==0:
            n//=r
            t*=r
            g+=t
        s*=g
    return s
cnt=0
result=[]
for q in range(7,ub+1,6):
    if spf[q]:
        continue
    cnt+=1
    H=5*q+8
    if fast_sigma(H)==10*q+6:
        assert sigma(H)==10*q+6
        result.append(q)
assert not result
print("Singleton delta=10, q≤",ub,":",cnt,"primes in the specified progression, no exact hits")
