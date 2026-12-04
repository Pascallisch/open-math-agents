"""Rational proximity bounds at the two long third-prime ranges, by their width-one root intervals."""
from fractions import Fraction as F
from math import isqrt,prod
from itertools import product
from functools import lru_cache
from bisect import bisect_left
from pathlib import Path
import json

@lru_cache(None)
def I(q,e):
    return F(q,q-1) if e is None else F(q**(1+e)-1,(q-1)*q**e)
def powers(q,lo=1):
    # At all omitted e the relative loss from replacing the block by its limit is <2^-120.
    out=[];e=lo
    while q**(e+1)<2**120:
        out.append(e);e+=1
    return [*out,None]
def minprime_table(n):
    table=bytearray(b'\x01')*(n+1)
    table[:2]=b'\0\0'
    for k in range(2,isqrt(n)+1):
        if table[k]:
            table[k*k::k]=b'\0'*((n-k*k)//k+1)
    return [q for q in range(10001,n+1,2) if table[q] and q&(q+1)]

def main():
    # All prime indices below 127 not in this set have a directly certified composite Mersenne number.
    actual=(2,3,5,7,13,17,19,31,61,89,107)
    def mersenne_prime_index(j):
        if j<2 or any(j%d==0 for d in range(2,int(j**0.5)+1)):return False
        if j==2:return True
        m=2**j-1;s=4
        for _ in range(j-2):s=(s*s-2)%m
        return s==0
    assert tuple(j for j in range(2,127) if mersenne_prime_index(j))==actual
    m0=(2,3,5)
    optional=[j for j in actual if j not in m0]
    mconst=prod(F(2**j,2**j-1) for j in m0)
    bvals=[(mconst*prod(F(2**j,2**j-1) for j in optional if j in sub),sub) for sub in
           (frozenset(j for j,b in zip(optional,mask) if b) for mask in product((0,1),repeat=len(optional)))]
    allp=minprime_table(10078039)
    for q,rcap in ((59,667867),(109,10078039)):
        primes=allp[:bisect_left(allp,rcap+1)]
        if q==59:uv=[(u,v) for u in (2,5) for v in powers(q,2)]
        else:uv=[(5,v) for v in powers(q)]+[(u,1) for u in powers(5,6)]
        least=F(1,10**9);where=None;count=0
        for u,v in uv:
            old=I(5,u)*I(q,v)
            for base,mask in bvals:
                A=base*old
                if A*I(primes[-1],1)>2+least or A*I(primes[0],None)<2-least:continue
                assert A<2
                R=2/(2-A)
                candidates={0,len(primes)-1}
                for v0 in (R-1,R):
                    k=bisect_left(primes,(v0.numerator+v0.denominator-1)//v0.denominator)
                    candidates.update(i for i in (k-1,k) if 0<=i<len(primes))
                for i in candidates:
                    r=primes[i]
                    for e in powers(r):
                        d=abs(A*I(r,e)-2)
                        count+=1
                        if d<least:least=d;where=(u,v,sorted(mask),r,e)
        assert least>F(1,10**13)+F(1,2**115)
        print('ordinary pair 5',q,'wider old-exponent masks',len(uv)*len(bvals),'exact candidate indices checked',count,
              'absolute radius',least,'decimal',float(least),'argmin',where,flush=True)
    # Loss from both saturated old or r exponents and the neglected binary tail.
    print('uniform close-to-two exclusion after finite-tail errors',F(1,10**13))

if __name__=='__main__':main()
