"""Enumerate squared-prime tails using inert Euler-factor divisors and sorted products."""
from bisect import bisect_left, bisect_right
from functools import lru_cache
from math import gcd
from sympy import primerange, factorint
import sys
@lru_cache(maxsize=None)
def full_factor_test(q):
    # All primes dividing this Euler factor must split in Q(sqrt(-33)).
    return all(ell>3 and pow(-33,(ell-1)//2,ell)==1 for ell in factorint(q*q+q+1))

class Families:
    def __init__(self,limit):
        self.limit=limit
        # An odd prime ell dividing sigma(q^2) must admit -33 as a square.
        self.rejections=[r for r in primerange(5,2001) if r%3==1 and pow(-33,(r-1)//2,r)==r-1]
        flags=bytearray([1])*(limit+1)
        for r in self.rejections:
            for x in range(1,r):
                if (x*x+x+1)%r==0:
                    flags[x::r]=bytes(len(flags[x::r]))
        self.primes=[q for q in primerange(23,limit+1) if q%3==2 and flags[q]]
        self.flags=flags

    def bounds(self,A,B,r,prev):
        if A>=B:raise ValueError('nondeficient state')
        def feasible(x):
            return A*(x*x+x+1)**r>B*x**(2*r)
        low=prev;high=max(2*prev,64)
        while feasible(high):high*=2
        while high-low>1:
            mid=(low+high)//2
            if feasible(mid):low=mid
            else:high=mid
        # Any first x fits x>prev and (B-A)x² >= A(x+1);
        # equality would make every further insertion overshoot the target.
        def not_cross(x):return (B-A)*x*x>A*(x+1)
        hi=low;lo=prev
        if hi<prev+1 or not not_cross(hi):return 1,0
        while hi-lo>1:
            mid=(hi+lo)//2
            if not_cross(mid):hi=mid
            else:lo=mid
        return hi,low

    def sieve(self,c,k,fast=False):
        K=142*((11**(c+1)-1)//10)
        L=1875*11**(c-1)
        counts=[0]*(k+1); widths=0;top=0; hits=[]; above=[]
        def recurse(A,B,prev,r,chosen):
            nonlocal widths,top
            counts[r]+=1
            if r==1:
                # For y²D=A(y+1)−1, the largest root sits in (A/D,A/D+1).
                d=B-A
                if d<=0:return
                y=A//d+1
                if y>prev and d*y*y==A*(y+1)-1:
                    hits.append((chosen,y))
                return
            lo,hi=self.bounds(A,B,r,prev)
            if hi<lo:return
            if r==2:
                widths+=hi-lo+1;top=max(top,hi)
            if fast and r==2:
                above.append((chosen,r,lo,hi))
                return
            if hi>self.limit:
                above.append((chosen,r,lo,hi))
            start=bisect_left(self.primes,lo)
            end=bisect_right(self.primes,hi)
            for i in range(start,end):
                q=self.primes[i]
                if A%q==0 or (r>=3 and not full_factor_test(q)):continue
                f=q*q+q+1
                if gcd(f,L)!=1:continue
                # For a prime divisor of B, divisibility of f is impossible too.
                if gcd(f,B)!=1:continue
                if A*f>=B*q*q:continue
                recurse(A*f,B*q*q,q,r-1,chosen+(q,))
        if k:
            recurse(K,L,22,k,())
        else:
            if K==L+1:hits.append(((),0))
        return counts,widths,top,hits,above
if __name__=='__main__':
    bound=int(sys.argv[1]);k=int(sys.argv[2]);fam=Families(bound)
    for c in (2,6):
        ct,w,hi,hits,above=fam.sieve(c,k)
        print(c,k,ct,w,hi,'integer terminal hits',hits,'uncovered',len(above),'first',above[:5],flush=True)
