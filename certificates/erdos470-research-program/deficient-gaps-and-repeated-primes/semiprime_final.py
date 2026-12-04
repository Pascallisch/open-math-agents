"""Independent check of the two narrow prime bands and conditioned reciprocal margins."""
from fractions import Fraction as F
from functools import reduce
from math import factorial, isqrt, lcm
from itertools import product
import numpy as np

def upper_exp(x):
    assert 0<=x<1
    return sum(x**j/factorial(j) for j in range(8))+x**8/factorial(8)/(1-x/9)

cap=4096
flags=np.ones((cap**2+1)//2,dtype=np.bool_)
flags[0]=False
for r in range(3,cap+1,2):
    if flags[r//2]:
        flags[r*r//2::r]=False
ps=2*np.flatnonzero(flags)+1
scale=10**15
prefix=np.r_[np.int64(0),np.cumsum((scale+ps-2)//(ps-1))]
def upper_product(lo,hi):
    start,end=ps.searchsorted([lo,hi],side='right')
    return upper_exp(F(int(prefix[end]-prefix[start]),scale))

worst=(0,0)
for raw in ps[:ps.searchsorted(cap)]:
    p=int(raw)
    if p<53: continue
    mids=[upper_product(p//2,p-1)]
    for ell in ps[ps.searchsorted(p//4,side='right'):ps.searchsorted(p//2,side='right')]:
        ell=int(ell)
        mids.append(F(ell+1,ell)*upper_product(p*p//(4*ell),p-1))
    ratio=F(4,3)*max(mids)*upper_product(p*p//4,p*p)/(2-F(4,p))
    assert ratio<1,(p,ratio)
    worst=max(worst,(ratio,p))
print('all primes 53 through 4093 pass; largest upper ratio at',worst[1], 'is below', (worst[0]*10**8).__ceil__(),'/ 10^8')

small=[int(r) for r in ps[:ps.searchsorted(47,side='right')]]
def envelopes(p):
    primes=[r for r in small if r<=p]
    choices=[]
    for r in primes:
        blocks=[(1,1)];power=1
        while power*r<=p:
            power*=r
            blocks.append((power,blocks[-1][1]+power))
        choices.append(blocks if r<p else [blocks[1]])
    coeff=lcm(*range(1,p+1,2))
    rows=[]
    for factors in product(*choices):
        n=s=1
        for a,b in factors:n*=a;s*=b
        if s>=2*n:continue
        numerator=coeff//p+sum(coeff//x for x in range(1,p+1,2) if n%x==0)
        rows.append((numerator,n,s))
    return coeff,rows
unconditioned=[]
for p in small:
    coeff,rows=envelopes(p)
    best=max(x for x,n,s in rows)
    delta=F(2*coeff-best,coeff)
    for raw in ps[ps.searchsorted(p,side='right'):]:
        q=int(raw)
        if F(2,q+1)<=delta:break
        valid=[(x,n) for x,n,s in rows if (q+1)*s<2*q*n]
        best2,n=max(valid)
        margin=2-F(best2,coeff)
        assert margin>=F(2,q+1)
        unconditioned.append((p,q,n,str(margin)))
print('pairs needing conditioned bound',unconditioned)
assert {row[:2] for row in unconditioned}=={(11,13),(17,19)}
