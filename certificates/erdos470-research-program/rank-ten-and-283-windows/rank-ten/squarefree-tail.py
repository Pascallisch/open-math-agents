"""Classify positive excess six at fixed rank assuming 5 absent, >=3 primes above 97."""
from math import gcd, isqrt
from functools import lru_cache
import sys
from sympy import nextprime, isprime, divisors
from collections import Counter

@lru_cache(maxsize=100000)
def after(p):
    return int(nextprime(p))

def visit(bases, m, s, need, small_slots):
    counts['nodes'] += 1
    if s >= 2*m:  # Cohen's primitivity theorem for odd positive excess <138
        return
    lower = bases[-1] if bases else 1
    def eligible(p):
        return p != 5 and gcd(p+1, m//gcd(3,m)) == 1 and s%p != 0
    if need == 2:
        d=2*m-s
        bound=s*s+d*(s-6)
        if bound<=0:
            return
        lower=max(lower, s//d)
        p=after(max(lower,97 if small_slots==0 else 2))
        if (s + isqrt(bound))//d - p > 5000:
            for f in divisors(bound):
                if f*f > bound:
                    break
                a, ar=divmod(s+f,d)
                b, br=divmod(s+bound//f,d)
                if ar==br==0 and p<=a<b and ((a<=97)+(b<=97))<=small_slots and isprime(a) and isprime(b):
                    rows.append(bases+(int(a),int(b)))
            return
        while d*p-s<=isqrt(bound):
            if eligible(p):
                q, rem=divmod(s*(p+1)-6,d*p-s)
                if not rem and q>p and q!=5 and ((p<=97)+(q<=97))<=small_slots and isprime(q):
                    rows.append(bases+(p,q))
            p=after(p)
        return
    p=after(max(lower,97 if small_slots==0 else 2))
    while True:
        if eligible(p):
            a,b=m,s
            t=p
            slots=small_slots
            for i in range(need):
                if slots==0 and t<=97:
                    t=101
                while not eligible(t):
                    t=after(t)
                a*=t
                b*=t+1
                slots-=int(t<=97)
                t=after(t)
            if b<=2*a:
                return
            visit(bases+(p,), m*p,s*(p+1), need-1,small_slots-int(p<=97))
        p=after(p)

if __name__=='__main__':
    for rank in map(int,sys.argv[1:]):
        counts=Counter()
        rows=[]
        visit((),1,1,rank,rank-3)
        print(rank,counts,rows,flush=True)
