"""Independent size-bounded check, enumerating the actual exponents of the first k-1 blocks."""
from argparse import ArgumentParser
from math import gcd, prod, isqrt
from functools import lru_cache
from collections import Counter

@lru_cache(maxsize=30000)
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
@lru_cache(maxsize=200000)
def suffix_min(prev,r,euler_required):
    # Lower bound for the size of r ordered new blocks, assigning the only single exponent
    # to the largest new prime when an Euler prime is still required.
    if r==0:return 1
    p=prev; v=1
    for _ in range(r):
        p+=2
        while not prime(p):p+=2
        v*=p*p
    return v//p if euler_required else v

def solve(K,X):
    c=Counter()
    def rec(m,s,prev,r,need):
        if m*suffix_min(prev,r,need)>X or s>=2*m:return
        c[r]+=1
        if r==1:
            d=2*m-s
            one,rem=divmod(s-4,d)
            q=s//d+1
            choices=set()
            if rem==0 and need:choices.add(one)
            if d*q<2*m:choices.add(q)
            for b in choices:
                if b<=prev or b%2==0 or (need and b%12!=1) or gcd(b,m*s)!=1:continue
                v=1;t=1;e=0
                while m*v*b<=X:
                    v*=b;t+=v;e+=1
                    if (e%4==1 if need else e%2==0) and s*t==2*m*v+4:
                        raise ValueError(('final block candidate; certify primality',m,b,e,m*v))
            return
        p=prev+2
        while m*p**(2*r-int(need))<=X and s*p**r>2*m*(p-1)**r:
            if prime(p) and s%p:
                for special in (False,True):
                    if special and (not need or p%12!=1 or gcd(p+1,m)>1):continue
                    after=need and not special
                    min_tail=suffix_min(p,r-1,after)
                    v=p if special else p*p
                    step=p**(4 if special else 2)
                    while m*v*min_tail<=X:
                        sv=(v*p-1)//(p-1)
                        if gcd(m,sv)==1:rec(m*v,s*sv,p,r-1,after)
                        v*=step
            p+=2
    rec(1,1,3,K,True)
    print('k',K,'actual prefix counts by remaining blocks',dict(sorted(c.items())),flush=True)

if __name__=='__main__':
    pa=ArgumentParser();pa.add_argument('digits',type=int);args=pa.parse_args()
    X=10**args.digits;K=10
    while suffix_min(3,K,True)<=X:solve(K,X);K+=1
    print('first impossible k',K,'minimum',suffix_min(3,K,True),flush=True)
