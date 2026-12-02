"""Reconstruct each surviving five-prime prefix, and test every admissible final product."""
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

def verify_small_primes():
    divisors=[d for d in range(1,1156) if 1155%d==0]
    safe=[]
    for p in range(389,2371,2):
        if any(p%t==0 for t in range(3,isqrt(p)+1,2)):
            continue
        if 395%gcd(385*p,384*(p+1)):
            continue
        available=1
        mask=(1<<2371)-1
        for d in divisors+[p*d for d in divisors if p*d<=2370]:
            available |= (available<<d)&mask
        if not (available>>2370)&1:
            safe.append(p)
    assert safe==[1213,1223]
    l=2371
    k=l**6
    s=(l+1)**6
    h=385*k-384*s
    assert h>0 and 1155*k*(384*s-395)<10**28*h


def check(primes, counts):
    z=prod(primes);a=384*prod(p+1 for p in primes);b=385*z;d=b-a;e=395
    assert d>0 and b%3 and b%2
    floor_n=(10**28+1155*z-1)//(1155*z)
    # Minimum powers of 2,3 in (x+1)(y+1) from the forced product xy mod 4,3.
    mod=4*a
    if (-e*pow(b,-1,4))%4==3:
        mod*=2
    if (-e*pow(b,-1,3))%3==2:
        mod*=3
    g=gcd(b,mod)
    if e%g:return
    modulus=mod//g
    target=-(e//g)*pow(b//g,-1,modulus)%modulus
    x=max(primes[-1]+2,a//d+1)
    if x%2==0:x+=1
    allowance=0
    while True:
        den=d*x-a
        num=a*(x+1)-e
        if num<=x*den:return
        start=max(floor_n,x*x)
        start+=(target-start)%modulus
        cap=x*num//den
        if start>cap:return
        if not allowance:allowance=max(48,isqrt(1+(cap-start)//modulus))
        if cap-start<=allowance*modulus:break
        y,rem=divmod(num,den)
        counts['direct odd x']+=1
        assert rem or y%2==0 or y<=x or x*y<floor_n,(primes,x,y)
        x+=2
    for product in range(start,cap+1,modulus):
        total,rem=divmod(d*product+e,a)
        assert rem==0
        total-=1
        discr=total*total-4*product
        counts['discriminants']+=1
        if discr<=0:continue
        root=isqrt(discr)
        if root*root!=discr or (total-root)%2:continue
        lo,hi=(total-root)//2,(total+root)//2
        assert lo<x or lo%2==0 or hi%2==0 or lo>=hi,(primes,lo,hi)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify_small_primes()
    c=Counter()
    for row in Path(sys.argv[1]).read_text().splitlines():
        ps=tuple(map(int,row.split()))
        if len(ps)==3:ps=(1213,1223,*ps)
        assert len(ps)==5
        check(ps,c); c['prefixes']+=1
    print(dict(c))
