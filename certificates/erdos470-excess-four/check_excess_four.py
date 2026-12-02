"""Exhaust every 3-free odd excess-four candidate through K distinct primes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod
import sys

def prime(p):
    if p==2:return True
    return p>2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))

@lru_cache(maxsize=100000)
def sigma(p,a):
    return (p**(a+1)-1)//(p-1)

def analyze(ps,euler,stats,last_ranges=None):
    """Return a strict deficient-prefix abundancy upper bound, check all terminal exponents."""
    if not ps: return Fraction(1)
    bases=prod(ps)
    if euler and gcd(euler+1,bases)>1: return 0
    steps=[4 if p==euler else 2 for p in ps]
    def next_exp(i,a):
        while gcd(sigma(ps[i],a),bases)>1:a+=steps[i]
        return a
    es0=tuple(next_exp(i,1 if p==euler else 2) for i,p in enumerate(ps))
    def dfs(es,free):
        stats['exponent boxes']+=1
        n=prod(p**a for p,a in zip(ps,es));s=prod(sigma(p,a) for p,a in zip(ps,es))
        if s>=2*n:
            if euler and s==2*n+4:raise AssertionError(('ODD WEIRD NUMBER',ps,es,n,s))
            if free:
                # One further increment gives E' = q E + sigma(cofactor); need a lower bound if E=0.
                # A one-prime prefix is always deficient.
                assert min(s//sigma(ps[i],es[i]) for i in free)>4
            return 0
        nu=prod(p if i in free else sigma(p,a) for i,(p,a) in enumerate(zip(ps,es)))
        de=prod(p-1 if i in free else p**a for i,(p,a) in enumerate(zip(ps,es)))
        if nu<2*de:
            if last_ranges is None:return Fraction(nu,de)
            # For the final block q^b, excess four forces q=(s-4)/(2n-s) at b=1.
            # For b>=2, h=s/(2n-s)<q<h+1. Over an exponent box h is monotone
            # with the current abundancy. The correction 4/(2n-s) is at most four.
            lo=max(ps[-1]+1,s//(2*n-s)-(0 if euler else 4))
            hi=(2*de-1)//(2*de-nu)
            if hi<lo:return 0
            if hi-lo<=80:
                last_ranges.append((lo,hi));return 0
        i=min(free,key=lambda i:ps[i]**(es[i]+1)); ep=list(es)
        ep[i]=next_exp(i,es[i]+steps[i])
        return max(dfs(es,free-{i}),dfs(tuple(ep),free))
    return dfs(es0,frozenset(range(len(ps))))

def run(K, omit=0):
    stats=Counter();by=Counter();maxp=Counter()
    def walk(ps,euler):
        d=len(ps);by[d]+=1
        if ps:maxp[d]=max(maxp[d],ps[-1])
        left=K-d
        if d and left==1:
            intervals=[]
            analyze(ps,euler,stats,intervals)
            done=set()
            for lo,hi in intervals:
                for p in range(lo|1,hi+1,2):
                    if p==omit or p in done or (not euler and p%12!=1):continue
                    done.add(p)
                    if prime(p):walk(ps+(p,),euler or p)
            return
        up=analyze(ps,euler,stats)
        if not up or not left:return
        start=5 if not ps else ps[-1]+2
        p=start
        while up.numerator * p**left > 2*up.denominator*(p-1)**left:
            if p!=omit and prime(p):
                if left>1 or euler:walk(ps+(p,),euler)
                if not euler and p%12==1:walk(ps+(p,),p)
            p+=2
    walk((),0)
    print('max distinct primes',K,'omit',omit,'support/Euler prefixes',sorted(by.items()),'max prime by index',sorted(maxp.items()),'boxes',stats['exponent boxes'],flush=True)
if __name__=='__main__':
    pa=ArgumentParser(description=__doc__);pa.add_argument('K',type=int);pa.add_argument('--omit',type=int,default=0);opt=pa.parse_args()
    if not __debug__:sys.exit('Assertions must be enabled')
    run(opt.K,opt.omit)
