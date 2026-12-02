"""Bound the power of five globally, then exclude fixed exponents using tail products."""
from bisect import bisect_left,bisect_right
from collections import Counter
from math import gcd,isqrt,prod
import sys

LIMIT=3_000_000
sieve=[True]*(LIMIT+1)
for i in range(2,isqrt(LIMIT)+1):
    if sieve[i]:
        sieve[i*i::i]=[False]*((LIMIT-i*i)//i+1)
primes=[p for p in range(7,LIMIT+1,2) if sieve[p]]

def cap(m,s,last,r):
    d=8*m-5*s
    if d<0:return (s-1)//(-d)
    assert d>0
    if r==1:
        top=(5*s-1)//d
        return s*(top+1)+40 if top>last else 0
    if r==2:
        p=(5*s+isqrt(25*s*s+5*s*d))//d
        if p<=last:return 0
        h=s*(p+1)
        return h*(5*h+1)+40
    bound=0
    for j in range(bisect_right(primes,last),len(primes)):
        p=primes[j]
        if 5*s*(p+1)**r<=8*m*p**r:return bound
        if gcd(m*p,s*(p+1))==1 and s*(p+1)%25:
            bound=max(bound,cap(m*p,s*(p+1),p,r-1))
    raise ArithmeticError('incomplete prime table for exponent bound')

def last_pair(n,s,last,c):
    d=2*n-s
    k=s*(2*n)-10*d
    if k<=0:return
    lo=max(last+1,s//d+1)
    hi=(s+isqrt(k-1))//d
    if hi<lo:return
    mod=4*s//gcd(2*n,4*s)
    g=gcd(2*n,4*s)
    residue=(-(10//g)*pow(2*n//g,-1,mod))%mod
    def product_at(p):return p*(s*(p+1)-10)//(d*p-s)
    at_end=product_at(hi)
    first=at_end+(residue-at_end)%mod
    while lo<=hi:
        last_product=product_at(lo)
        if last_product<first:return
        if (last_product-first)//mod<=hi-lo:
            for ab in range(first,last_product+1,mod):
                c['product checks']+=1
                u,rem=divmod(d*ab+10,s)
                assert not rem
                delta=(u-1)**2-4*ab
                if delta>0 and isqrt(delta)**2==delta and (u-1-isqrt(delta))%2==0:
                    p=(u-1-isqrt(delta))//2
                    if lo<=p<=hi: raise ArithmeticError(('ordered pair',n,s,p,ab//p))
            return
        c['direct checks']+=1
        q,rem=divmod(s*(lo+1)-10,d*lo-s)
        if not rem and q>lo:raise ArithmeticError(('ordered pair',n,s,lo,q))
        lo+=1

def check(n,s,last,r,c):
    c['states']+=1
    d=2*n-s
    assert d>0
    if 10%gcd(2*n,(1<<r)*s):return
    if r==1:
        p,rem=divmod(s-10,d)
        if not rem and p>last: raise ArithmeticError(('integer final factor',n,p))
        return
    if r==2:last_pair(n,s,last,c);return
    start=bisect_left(primes,max(last+1,s//d+1))
    small=[]
    for j in range(start,len(primes)):
        p=primes[j]
        if 10%gcd(2*n*p,(1<<(r-1))*s*(p+1))==0:
            small.append(p)
            if len(small)==r:break
    if len(small)!=r:raise ArithmeticError('table bound for distinct minima')
    if s*prod(p+1 for p in small)<=2*n*prod(small):return
    for j in range(start,len(primes)):
        p=primes[j]
        if s*(p+1)**r<=2*n*p**r:return
        if 10%gcd(2*n*p,(1<<(r-1))*s*(p+1))==0:
            check(n*p,s*(p+1),p,r-1,c)
    raise ArithmeticError('incomplete fixed-exponent prime table')

def run(k):
    bound=cap(1,1,5,k)
    x=25;a=2;c=Counter()
    while x<=bound:
        check(x,(5*x-1)//4,5,k,c)
        x*=5;a+=1
    print(k,'X cap',bound,'largest exponent',a-1,dict(c),flush=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    for k in map(int, sys.argv[1:]):
        run(k)
