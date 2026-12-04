"""Reproduce Duet's central-gap census, replace floating thresholds with integers and refine the minimum exterior prime."""
from bisect import bisect_right
from itertools import accumulate
from math import gcd,isqrt
from functools import cache
from collections import Counter

@cache
def divisors(n):
    low=[k for k in range(1,isqrt(n)+1) if n%k==0]
    return low+[n//k for k in reversed(low) if k*k!=n]

def represents(limit,ds):
    reachable=1
    mask=(1<<(limit+1))-1
    for d in ds:
        if d<=limit:
            reachable=(reachable | reachable<<d)&mask
    return reachable

def rank(h,sigma,minimum,forbid):
    a,b=sigma,2*h
    start=bisect_right(primes,minimum)
    k=0
    for p in primes[start:]:
        if forbid%p==0:
            continue
        k+=1;a*=p;b*=p-1
        if a>b:
            return k
    raise ValueError('prime sieve too short')

sieve=bytearray([1])*200001
sieve[:2]=bytes(2)
for p in range(2,isqrt(len(sieve))+1):
    if sieve[p]:
        sieve[p*p::p]=bytes(len(sieve[p*p::p]))
primes=[p for p in range(2,len(sieve)) if sieve[p]]
rows=[]
preserved=0
controls=0
for h in range(105,105*1201+1,210):
    ds=divisors(h)[:-1];s=sum(ds);sigma=h+s;d=h-s
    if d<=0: continue
    mask=(1<<(s+1))-1
    if mask^represents(s,ds) != (1<<2)|(1<<(s-2)):continue
    if (2*h)%d==0:
        preserved+=1;continue
    admissible=[e for e in range(s+1,h) if e%gcd(h,sigma)==0 and 2*h%gcd(e,sigma)==0
                and (sigma%4!=0 or e%4==2) and (isqrt(h)**2==h or e%2==0)]
    assert admissible
    base=rank(h,sigma,s,1)
    improved=rank(h,sigma,min(admissible),h*sigma)
    rows.append((h,len(admissible),base,improved,min(admissible),max(admissible)))
    q=-(-s//d)
    if s%d and q<len(sieve) and sieve[q] and h%q:
        E=sigma*(q+1)-2*h*q
        assert s<E<h and q<E
        assert represents(E,divisors(h*q)[:-1])>>E&1
        controls+=1
print('preserved / nonpreserved cores, positive semiperfect controls:',preserved,len(rows),controls)
print('admissible counts min,max:',min(r[1] for r in rows),max(r[1] for r in rows))
print('Duet minimum ranks min,max:',min(r[2] for r in rows),max(r[2] for r in rows))
print('refined ranks min,max; number raised:',min(r[3] for r in rows),max(r[3] for r in rows),sum(r[3]>r[2] for r in rows))
print('sample',next(r for r in rows if r[0]==91455))
print('largest rank gain:',max(rows,key=lambda r:r[3]-r[2]))
assert (preserved,len(rows),controls)==(6,40,12)
assert (min(r[2] for r in rows),max(r[2] for r in rows))==(28,627)
