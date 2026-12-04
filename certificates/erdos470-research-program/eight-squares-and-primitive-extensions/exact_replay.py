"""Different interval bound, independent primality sieve, and quadratic terminal test."""
from math import gcd,isqrt,prod
from functools import lru_cache
from bisect import bisect_right
import sys

LIMIT=250000
def primes_upto(n):
    composite=bytearray(n+1)
    for p in range(2,isqrt(n)+1):
        if not composite[p]:
            for i in range(p*p,n+1,p):
                composite[i]=1
    return [p for p in range(2,n+1) if not composite[p]]
primes=primes_upto(LIMIT)

def splits(p):
    # Multiplying by the square 4 does not change the residue test.
    return p>3 and pow((-132)%p,p//2,p)==1

@lru_cache(None)
def eligible(q):
    n=q*q+q+1
    for d in primes:
        if d*d>n:break
        if n%d==0:
            if not splits(d):return False
            while n%d==0:n//=d
    return n==1 or splits(n)

def inspect(K,L,count):
    if count==0:return [()] if K==L+1 else [],0,0
    trials=0;top=0;solutions=[]
    def rec(a,d,left,base):
        nonlocal trials,top
        if left==1:
            trials+=1
            # If the positive quadratic root is integral the discriminant is square.
            rad=a*a+4*d*(a-1);t=isqrt(rad)
            if t*t==rad and (a+t)%(2*d)==0:
                last=(a+t)//(2*d)
                if last>(base[-1] if base else 22):
                    # Return even a composite terminal as an upstream candidate.
                    solutions.append(base+(last,))
            return
        # If x is the smallest remaining prime, then
        # a/(a+d) > (1-1/x)^left >= 1-left/x.
        # Every proper prefix stays strictly deficient.
        hi=(left*(a+d)-1)//d
        top=max(top,hi)
        if hi>LIMIT:raise ValueError(('uncovered',base,hi))
        prev=base[-1] if base else 22
        for j in range(bisect_right(primes,max(prev,a//d)),bisect_right(primes,hi)):
            q=primes[j]
            if q%3!=2 or a%q==0:continue
            euler=q*q+q+1
            if gcd(euler,L)!=1 or (left>=3 and not eligible(q)):continue
            dd=d*q*q-a*(q+1)
            if dd>0:
                rec(a*euler,dd,left-1,base+(q,))
    rec(K,L-K,count,())
    return solutions,trials,top

if __name__=='__main__':
    planted=(23,41,71,101,131,173,233)
    K=13942000717565664356205513088346120143805373511287975322
    L=15577773893110269223241626732213804815784515332246938857
    assert K*prod(p*p+p+1 for p in planted)-L*prod(p*p for p in planted)==1
    s,n,top=inspect(K,L,7)
    assert planted in s
    print('positive seven-base control',s,'terminal calls',n,'cap',top,flush=True)
    for c in (2,6):
        K=142*sum(11**i for i in range(c+1))
        L=1875*11**(c-1)
        for k in range(8):
            s,n,top=inspect(K,L,k)
            print('exponent',c,'exterior primes',k,'hits',s,'terminal calls',n,'max bound',top,flush=True)
            assert not s
