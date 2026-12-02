"""Check every fifth prime using the first-crossing exponent bound and the product verifier."""
from bisect import bisect_left,bisect_right
from collections import Counter
from math import gcd,prod
from pathlib import Path
import sys
directory=Path(__file__).resolve().parent
sys.path[:0]=[str(directory),str(directory.parent),str(directory.parent/'four-prime-replay')]
from finish23 import next_primes
from focus19 import cap
from four import primes,roots
from paired import next_candidates

CORE=(7,19,23,31)

def windows(fifth,maximum):
    m=prod(CORE)*fifth
    s=prod(p+1 for p in CORE)*(fifth+1)
    for exponent in range(2,maximum+1):
        x=3**exponent
        B=x*m//3
        A=(3*x-1)//2*s//6
        if gcd(A,B)!=1:continue
        for p in next_primes(A,B,fifth,4):
            z=A*(p+1);g=B*p-z
            lower=max(p+1,z//g+1)
            upper=(3*z+4*z//p)//g
            if lower<=upper:yield exponent,p,A,B,lower,upper

def run():
    m=prod(CORE);s=prod(p+1 for p in CORE)
    limit=cap(m,s,CORE[-1],5)
    assert 3**80<=limit<3**81
    fifths=next_candidates(CORE)
    print('X cap',limit,'maximum exponent',80,'fifth cofactor primes',fifths)
    for fifth in fifths:
        jobs=list(windows(fifth,80))
        available=list(primes(7,max((hi for *_,hi in jobs),default=7)))
        count=Counter()
        for exponent,p,A,B,lo,hi in jobs:
            count['p']+=1
            for index in range(bisect_left(available,lo),bisect_right(available,hi)):
                q=available[index];b=A*(p+1)*(q+1);a=B*p*q
                if b*(q+1)**2<=a*q*q or gcd(a,b)!=1:continue
                count['pq']+=1
                for r,t in roots(a,b,q,count,cap=8000):
                    raise ArithmeticError(('integer solution',exponent,fifth,p,q,r,t))
        print('fifth',fifth,'exponents',2,80,'counts',dict(count),'ordered completions',0,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
