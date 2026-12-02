"""Finite generic-exponent search, allowing arbitrary sizes of the prime bases."""
from math import gcd,isqrt
from fractions import Fraction
from functools import lru_cache
from collections import Counter
from argparse import ArgumentParser

@lru_cache(maxsize=8192)
def base_primes(n):
    a=bytearray(b'\x01')*(n+1);a[:2]=bytes(2)
    for x in range(2,isqrt(n)+1):
        if a[x]:
            a[x*x::x]=bytes((n-x*x)//x+1)
    return [x for x in range(2,n+1) if a[x]]

def primes_between(lo,hi):
    if lo>hi:return
    if isqrt(hi)>4_000_000:
        raise ArithmeticError(("large prime interval requires a different sieve", lo, hi))
    small=base_primes(1<<isqrt(hi).bit_length())
    for low in range(lo,hi+1,200000):
        high=min(hi,low+199999)
        a=bytearray(b'\x01')*(high-low+1)
        for p in small:
            if p*p>high:break
            first=max(p*p,((low+p-1)//p)*p)
            if first<=high:a[first-low::p]=bytes((high-first)//p+1)
        yield from (low+i for i,x in enumerate(a) if x)

def ceiling(s,m,r):
    lo,hi=1,2
    while s*hi**r>2*m*(hi-1)**r:lo,hi=hi,2*hi
    while hi-lo>1:
        t=(lo+hi)//2
        if s*t**r>2*m*(t-1)**r:lo=t
        else:hi=t
    return lo

def run(k,cap):
    stats=Counter()
    def dfs(m,s,prev,r,fuel,need):
        assert fuel>=0 and s<2*m
        stats[r]+=1
        deficit=2*m-s
        if r==1:
            assert s>8 # the elementary lemma disposes of all k<=5 before this search
            for e in range(1 if need else 2,(1 if need else 2)+fuel+1,4 if need else 2):
                q,rem=divmod(s-8,deficit) if e==1 else (s//deficit+1,0)
                if rem or q<=prev or q%2==0 or q==7 or need and q%4!=1 or q==5 and m%3==0:continue
                if gcd(m*s,q)!=1 or (s-8)%q:continue
                if s*(q**(e+1)-1)==(q-1)*(2*m*q**e+8):
                    raise RuntimeError(('certify final base',m,q,e))
            return
        lo=max(prev+1,s//deficit+1,3)
        hi=ceiling(s,m,r)
        if hi<lo:return
        for p in primes_between(lo,hi):
            if p==7 or p==5 and m%3==0 or s%p==0:continue
            for euler in (False,True):
                if euler and (not need or p%4!=1 or (m%3==0 and p%3!=1) or gcd(p+1,m)>1):
                    continue
                minimum=1 if euler else 2
                for e in range(minimum,minimum+fuel+1,4 if euler else 2):
                    pe=p**e; se=(pe*p-1)//(p-1)
                    if gcd(m,se)!=1 or s*se>=2*m*pe:continue
                    dfs(m*pe,s*se,p,r-1,fuel-e+minimum,need and not euler)
    dfs(1,1,1,k,cap-(2*k-1),True)
    print('k',k,'nodes',sum(stats.values()),'terminal',stats[1],flush=True)

if __name__=='__main__':
    ap=ArgumentParser(description=__doc__);ap.add_argument('max_omega',type=int)
    a=ap.parse_args();assert __debug__ and a.max_omega>=11
    for k in range(6,(a.max_omega+1)//2+1):run(k,a.max_omega)
