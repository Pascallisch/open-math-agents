"""Check the possible first three cofactor primes for k=8."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from search import unknown
from audit import exponents, fixed

def allowed(M,S,r,last):
    out=[]
    for q in range(last+2,10000,2):
        if 3*S*(q+1)**r<=4*M*q**r:return out
        if all(q%d for d in range(3,isqrt(q)+1,2)) and gcd(q*M,(q+1)*S)==1 and S*(q+1)%9:
            out.append(q)
    raise AssertionError('upper bound not reached')

def reject(M,S,last,r):
    primary=Counter()
    unknown(M,S,last,r,primary)
    cap=exponents(M,S,last,r)
    X=9
    check=Counter()
    while X<=cap:
        if gcd(M,((3*X-1)//2)*S)==1:
            fixed(X*M,((3*X-1)//2)*S,last,r,check)
        X*=3
    print((M,last,r),'X cap',cap,'primary free/fixed nodes',sum(v for k,v in primary.items() if isinstance(k,tuple)),
          'independent fixed nodes',sum(v for k,v in check.items() if isinstance(k,tuple)),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    reject(1,1,7,8)
    seconds=allowed(7,8,7,7)
    assert seconds==[11,19,23,29,31,37,43]
    for p in seconds:
        if p!=11:reject(7*p,8*(p+1),p,6)
    thirds=allowed(77,96,6,11)
    assert thirds==[19,31,37,61,67,73,79]
    for p in thirds:
        if p not in (19,31):reject(77*p,96*(p+1),p,5)
    print('Eight cofactor primes force the first three to be 7,11,19 or 7,11,31.')
