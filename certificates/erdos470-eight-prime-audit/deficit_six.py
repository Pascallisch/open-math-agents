"""Enumerate squarefree tail prefixes with deficiency six, through four tail primes."""
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import compress
from math import gcd, isqrt
from functools import cache
from itertools import count
from math import prod
from sympy import factorint
import sys


@cache
def certified_prime(p):
    if p < 1000000:
        return p >= 2 and (p == 2 or p%2 and all(p%q for q in range(3,isqrt(p)+1,2)))
    parts=certified_factors(p-1)
    for v in count(2):
        if pow(v,p-1,p)!=1:return False
        if all(pow(v,(p-1)//q,p)!=1 for q,_ in parts):return True


def certified_factors(n):
    parts=[(int(p),int(e)) for p,e in factorint(n).items()]
    assert prod(p**e for p,e in parts)==n
    assert all(e>=1 and certified_prime(p) for p,e in parts)
    return parts


def lower_factors(n):
    top=isqrt(n)
    ds=[1]
    for p,e in certified_factors(n):
        previous=ds[:]
        for i in range(1,e+1):
            v=p**i
            ds.extend(z*v for z in previous if z*v<=top)
    return ds


def primes_through(upper):
    sieve=bytearray([1])*(upper+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(upper)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((upper-p*p)//p+1)
    return list(compress(range(upper+1),sieve))


def terminal(prefix,a,b,counts,minimum):
    # a (x+1)(y+1) = bxy - 1.
    d=b-a
    x=max(minimum, prefix[-1]+2 if prefix else minimum, a//d+1)
    if x%2==0:x+=1
    mod=4*a
    if pow(b,-1,4)==3:mod*=2
    if pow(b,-1,3)==2:mod*=3
    assert gcd(b,mod)==1
    residue=pow(b,-1,mod)
    budget=0
    while True:
        den=d*x-a;num=a*(x+1)+1
        assert den>0
        if num<=x*den:return
        bottom=x*x
        start=bottom+(residue-bottom)%mod
        cap=x*num//den
        if start>cap:return
        if not budget:
            budget=max(50,isqrt((cap-start)//mod+1))
            if budget>3000:
                n=a*b+d
                counts['factored hyperbolas']+=1
                for f in lower_factors(n):
                    i,rem=divmod(a+f,d)
                    j,later=divmod(a+n//f,d)
                    if not rem and not later and x<=i<j and i%2 and j%2:
                        yield prefix+(i,j)
                return
        if cap-start<=budget*mod:break
        y,r=divmod(num,den)
        counts['direct']+=1
        if r==0 and y>x and y%2:
            yield prefix+(x,y)
        x+=2
    for t in range(start,cap+1,mod):
        s,remainder=divmod(d*t-1,a)
        assert remainder==0
        s-=1
        disc=s*s-4*t
        counts['discriminants']+=1
        if disc<=0:continue
        root=isqrt(disc)
        if root*root!=disc or (s-root)%2:continue
        p,q=(s-root)//2,(s+root)//2
        if p>=x and p<q and p%2 and q%2:yield prefix+(p,q)


def enumerate_roots(length,minimum=389):
    counts=Counter()
    primes=primes_through(100_000)
    def run(prefix,a,b,r):
        counts['nodes',r]+=1
        d=b-a
        assert d>0 and gcd(a,b)==1
        if r==1:
            p,left=divmod(a+1,d)
            if not left and p>=minimum and (not prefix or p>prefix[-1]):yield prefix+(p,)
            return
        if r==2:
            yield from terminal(prefix,a,b,counts,minimum)
            return
        low=max(minimum,prefix[-1]+2 if prefix else minimum,a//d+1)
        hi=r*b//d
        assert hi<=primes[-1]
        for i in range(bisect_left(primes,low),bisect_right(primes,hi)):
            p=primes[i]
            if b*p**r-a*(p+1)**r>1:break
            if a%p and gcd(b,p+1)==1:
                yield from run(prefix+(p,),a*(p+1),b*p,r-1)
    candidates=list(run((),384,385,length))
    print('length',length,'checks',dict(counts),'integer candidates',len(candidates),flush=True)
    true=[]
    for t in candidates:
        from math import prod
        assert 385*prod(t)-384*prod(q+1 for q in t)==1
        print(t,flush=True)
        if not any(v%f==0 and 1<f<v for v in t for f in (5,7,727,5077)):
            assert all(certified_prime(v) for v in t)
            true.append(t)
    assert true==([(547,1291)] if length==2 else [])


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:]==['--upper-five']:
        enumerate_roots(5,1153)
    elif not sys.argv[1:]:
        for i in range(1,5):enumerate_roots(i)
    else:raise SystemExit('Usage: deficit_six.py [--upper-five]')
