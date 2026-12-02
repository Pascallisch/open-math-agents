"""Test small excesses in the eleven-factor case divisible by 1155."""
from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder))
from check_eleven_2310_high_primes import prime_list, integer_pairs

FANG=10**28
CORE=[d for d in range(1,1156) if 1155 % d==0]
P=prime_list(1000000)

def defeats(excess, low):
    """Use all divisors up to excess from the proper divisor 1155 times the lows."""
    divisors=CORE.copy()
    for p in low:
        divisors += [d*p for d in divisors if d*p<=excess]
    mask=(1<<(excess+1))-1
    avail=1
    for d in divisors:
        avail |= (avail<<d)&mask
    return (avail>>excess)&1

def explore(z,s,last,r,e,counts):
    counts['visited',r]+=1
    a=384*s
    b=385*z
    d=b-a
    assert d>0
    if e % gcd(a*(2**r),b):
        return
    low=max(last+1,a//d+1)
    start=bisect_left(P,low)
    minima=[]
    for ix in range(start,len(P)):
        p=P[ix]
        if e%gcd(b*p,a*(p+1))==0:
            minima.append(p)
            if len(minima)==r:break
    if len(minima) < r:
        # Distinct increasing odd primes are at least two apart.
        minima=[low+2*i for i in range(r)]
    k=prod(minima[:-1]);j=prod(p+1 for p in minima[:-1]);h=b*k-a*j
    if a*j*(minima[-1]+1)<=b*k*minima[-1]:
        return
    if h>0:
        # For a fixed tail product T the largest product of successors occurs
        # when the first r-1 factors are moved down to their individual minima.
        top=k*(a*j-e)//h
        bottom=max(k*minima[-1], (FANG+1155*z-1)//(1155*z))
        mod0=a*(2**r);g=gcd(mod0,b);modulus=mod0//g
        residue=-(e//g)*pow(b//g,-1,modulus)%modulus
        if bottom+(residue-bottom)%modulus>top:return
    counts['admissible',r]+=1
    if r==2:
        low=minima[0]
        high=(a+isqrt(a*(a+d)-e*d))//d
        if low<=high:
            for x,y in integer_pairs(a,d,low,high,e):
                assert 1155*z*x*y<FANG, ('integer pair',e,z,x,y,1155*z*x*y)
        return
    assert r>=3
    # Successor p must leave the known prefix deficient since it is proper.
    for ix in range(start,len(P)):
        p=P[ix]
        if a*(p+1)**r<=b*p**r:return
        if e%gcd(b*p,a*(p+1))==0:
            explore(z*p,s*(p+1),p,r-1,e,counts)
    raise RuntimeError('Need larger prime table')

def verify(excess):
    assert excess%6==0 and gcd(excess//6,6)==1 and 2310<=excess<10000
    e=excess//6
    lows=[p for p in P[bisect_left(P,389):bisect_left(P,excess+1)] if e%gcd(385*p,384*(p+1))==0 and not defeats(excess,[p])]
    counts=Counter()
    for k in range(1,min(len(lows),7)+1):
        for xs in combinations(lows,k):
            if xs[0]>2297 or defeats(excess,xs):continue
            z=prod(xs);s=prod(p+1 for p in xs)
            if e%gcd(385*z,384*s):continue
            if k==7:
                assert 384*s!=385*z+e or 1155*z<FANG
                continue
            if 385*z<=384*s:continue
            if k==6:
                d=385*z-384*s; y,rest=divmod(384*s-e,d)
                assert rest or y<=excess or 1155*z*y<FANG
                continue
            explore(z,s,excess,7-k,e,counts)
    print('E',excess,'small primes',lows,'counts',dict(sorted(counts.items())),flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    ap=ArgumentParser(description=__doc__);ap.add_argument('low',type=int);ap.add_argument('high',type=int);args=ap.parse_args()
    for e in range((args.low+5)//6,args.high//6+1):
        if gcd(e,6)==1:verify(6*e)
