"""Independent bounded search: form square blocks first, recover the Euler prime last."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt

@lru_cache(maxsize=120_000)
def isprime(p):
    return p > 2 and p % 2 == 1 and all(p % j for j in range(3, isqrt(p)+1, 2))

@lru_cache(maxsize=120_000)
def next_squares(last, count):
    result = 1
    for _ in range(count):
        last += 2
        while last == 7 or not isprime(last):
            last += 2
        result *= last * last
    return result

def first_euler(m,s):
    for p in range(5,102,4):
        if isprime(p) and m%p and s%p and gcd(p+1,m)==1 and (m%3 or p!=5):
            return p
    # All admissible Euler primes exceed 101 if the list above is exhausted.
    return 105

def solve(k,maximum):
    stats=Counter()
    def extend(m,s,last,left):
        if 2*m <= s:
            return
        minimum = first_euler(m,s)
        if m * minimum * next_squares(last,left) > maximum:
            return
        stats[left] += 1
        if left==0:
            if m == 1:
                return
            d=2*m-s
            p,rem=divmod(s-8,d)
            if rem==0 and p>=minimum and p%4==1 and (p!=5 or m%3) and gcd(p,m*s)==1 and m*p<=maximum:
                raise RuntimeError(('Euler exponent one: certify the candidate',m,p))
            # For an Euler exponent >=5, m*p has negative excess and p<2m/d.
            p=s//d+1
            if minimum<=p and p%4==1 and (p!=5 or m%3) and gcd(p,m*s)==1 and p*d<2*m:
                v=p**5
                while m*v<=maximum:
                    if s*((v*p-1)//(p-1))==2*m*v+8:
                        raise RuntimeError(('Euler prime power: certify the candidate',m,p,v))
                    v*=p**4
            return
        q=last+2
        while m*minimum*q**(2*left)<=maximum and s*minimum*q**left > 2*m*(minimum-1)*(q-1)**left:
            if q!=7 and (q!=5 or m%3) and isprime(q) and s%q:
                v=q*q
                floor=minimum*next_squares(q,left-1)
                while m*v*floor<=maximum:
                    sqsum=(v*q-1)//(q-1)
                    if gcd(m,sqsum)==1:
                        extend(m*v,s*sqsum,q,left-1)
                    v*=q*q
            q+=2
    extend(1,1,1,k-1)
    print('k',k,'square cofactors taken to terminal',stats[0], 'nodes',sum(stats.values()),flush=True)
    return stats[0]

if __name__=='__main__':
    par=ArgumentParser(description=__doc__)
    par.add_argument('decimal_exponent',type=int)
    par.add_argument('--min-k',type=int,default=1);par.add_argument('--max-k',type=int)
    a=par.parse_args();limit=10**a.decimal_exponent; k=a.min_k
    if a.min_k<1 or a.decimal_exponent<1:par.error('Use positive arguments')
    total=0
    while 5*next_squares(1,k-1)<=limit and (a.max_k is None or k<=a.max_k):
        total+=solve(k,limit);k+=1
    print('completed; square cofactors',total,'next k',k,'smallest possible size',5*next_squares(1,k-1),flush=True)
