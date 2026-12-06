"""Independent direct-q check for E=6, odd powered exponent b>=5, odd m<=20000."""
from math import isqrt
from bisect import bisect_right

limit=20000
N=limit+1
spf=list(range(N))
for p in range(2,isqrt(N-1)+1):
    if spf[p]==p:
        for k in range(p*p,N,p):
            if spf[k]==k:spf[k]=p
def ceil5(power: int) -> int:
    lo,hi=0,1
    while hi**5<power:hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**5<power:lo=mid
        else:hi=mid
    return hi
def sigma_square(m: int) -> int:
    n=m;s=1
    while n>1:
        p=spf[n];e=0
        while n%p==0:n//=p;e+=1
        s*=(p**(2*e+1)-1)//(p-1)
    return s
cores=[]
for m in range(1,limit+1,2):
    s=sigma_square(m);d=2*m*m-s
    if d<=0:continue
    upper=max(3,(2*s+d-1)//d,ceil5((4*m*m*s+d-1)//d))
    cores.append((m,s,d,upper))
cap=max(row[-1] for row in cores)
flags=bytearray(b'\x01')*(cap+1)
flags[0]=flags[1]=0
for a in range(2,isqrt(cap)+1):
    if flags[a]:
        for b in range(a*a,cap+1,a):
            flags[b]=0
primes=[p for p in range(3,cap+1,2) if flags[p]]
defc=len(cores);qtests=htests=0
for m,s,d,upper in cores:
    for q in primes[:bisect_right(primes,upper)]:
        if m%q==0:continue
        qtests+=1
        c=d*(q-1)-s
        assert c%2
        if c<0:
            z_cap=(s-1)//(-c)
        else:
            p_max=(s*q-1)//c
            z_cap=s*(p_max+1)+6*(q-1)
        for_exp=q**5
        while for_exp<=z_cap:
            htests+=1
            p,rem=divmod(s*q*for_exp-s-6*(q-1),c*for_exp+s)
            if not rem and p>=3 and p%2 and p!=q and m%p:
                raise AssertionError((m,p,q,for_exp))
            for_exp*=q*q
print(defc,"deficient cores,",qtests,"direct q tests,",htests,"geometric powers; no algebraic candidates")
