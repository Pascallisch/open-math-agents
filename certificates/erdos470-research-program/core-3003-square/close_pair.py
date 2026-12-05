"""Recover a pair of close exterior primes from the exact saturated ratio of a run."""
import argparse
from collections import Counter
from math import isqrt
import json
from pathlib import Path

V=3003**2
Y=2*(V-832)
X=22022
K=22021

def sieve(n):
    flags=bytearray([1])*(n+1)
    flags[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p]=bytes((n-p*p)//p+1)
    return flags

def enumerate_pairs(half_gap):
    flags=sieve(Y)
    primes=[p for p in range(V+1,Y+1) if flags[p]]
    return scan(primes, flags, half_gap, X, K)


def scan(primes, flags, half_gap, x, k0):
    counts=Counter()
    rows=[]
    end=0
    num,den=x,k0
    v3=V**3
    for start,first in enumerate(primes):
        while end<len(primes) and 2*num<(V+1)*(num-den):
            p=primes[end]
            num*=p-1
            den*=p
            end+=1
        if 2*num<(V+1)*(num-den):
            break
        j=end
        n,m=num,den
        while n>m and 2*n<(Y+1)*(n-m):
            k=j-start+2
            if 410<=k<=818:
                counts['midpoint_runs']+=1
                ell=n-m
                u=2*n//ell
                target=ell*u*u-n*(2*u-1)
                if target<ell*half_gap**2:
                    lo2=max(1,target//ell+1)
                    hi2=min(half_gap**2,(v3*target+k*m*u*u-1)//(v3*ell+k*m))
                    if lo2<=hi2:
                        low=isqrt(lo2-1)+1
                        high=min(isqrt(hi2),u-V-1,Y-u)
                        low+=((u+low)%2==0)
                        for h in range(low,high+1,2):
                            counts['odd_pairs']+=1
                            p,q=u-h,u+h
                            if flags[p] and flags[q] and not (first<=p<=primes[j-1] or first<=q<=primes[j-1]):
                                counts['fresh_prime_pairs']+=1
                                rows.append([first,primes[j-1],k,p,q])
            if j==len(primes):
                break
            p=primes[j]
            n*=p-1
            m*=p
            j+=1
        assert num%(first-1)==den%first==0
        num//=first-1
        den//=first
    return dict(palette=len(primes),max_gap=2*half_gap,counts=counts,rows=rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--half-gap',type=int,default=1000)
    args=parser.parse_args()
    assert 1<=args.half_gap<=2000
    print(json.dumps(enumerate_pairs(args.half_gap),separators=(',',':')))
