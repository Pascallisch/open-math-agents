"""Alternative two-block replay using the bilinear product and the excess recurrence."""
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt
import sys


def odd_primes(high):
    composite = bytearray(high//2+1)
    for i in range(3,isqrt(high)+1,2):
        if not composite[i//2]:
            start=i*i//2
            composite[start::i]=bytes([1])*((len(composite)-1-start)//i+1)
    return [i for i in range(3,high+1,2) if not composite[i//2]]


def final(m,s,lower,c):
    d=2*m-s
    for q in range(max(lower+1,(s-2+d-1)//d), (2*m-1)//d+1):
        if q%2==0 or gcd(m,q)!=1: continue
        excess=-d
        k=0
        while excess<2:
            excess=excess*q+s
            k+=1
        c['integer base orbits']+=1
        if excess==2:
            raise RuntimeError(f'Exact completion: prefix {m} and base {q} exponent {k}')


def replay(m,s,primes,c):
    final(m,s,1,c)
    d=2*m-s
    for p in primes[bisect_right(primes,s//d):bisect_right(primes,(4*m-1)//d)]:
        if m%p==0:continue
        # An excess-two extension is impossible if p already divides sigma(m).
        if s%p==0:continue
        gap=d*p-2*m
        if gap<0:
            bound=s//(-gap)
        else:
            assert gap>0
            limit=(2*m*(p-1)-1)//gap
            if limit<=p:continue
            bound=s*limit+(p-1)*(limit-1)*(2*m*s+2*s*p*limit)
        v=m*p
        vs=s*(p+1)
        while v<=m*bound and vs<2*v:
            # Coprimality of any prefix formed of complete blocks is necessary.
            if gcd(v,vs)==1:
                c['coprime prefix powers']+=1
                final(v,vs,p,c)
            v*=p
            vs=vs*p+s


if __name__=='__main__':
    seeds=[tuple(map(int,x.split())) for x in sys.stdin if x.strip()]
    primes=odd_primes(max((4*m-1)//(2*m-s) for m,s in seeds))
    counts=Counter()
    for m,s in seeds:replay(m,s,primes,counts)
    print('independent replay',len(seeds),dict(counts))
