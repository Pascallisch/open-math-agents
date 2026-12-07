"""Opposite order at both the two exterior primes and the square core."""
import argparse
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt
from sympy import factorint,isprime,primerange


def divisors_from_factors(factors):
    ds=[1]
    for p,k in factors.items():
        ds=[d*p**j for d in ds for j in range(k+1)]
    return sorted(ds)


def pairs(limit):
    for p0 in primerange(7,2*limit):
        p=int(p0)
        n=6*p*p+3*p-1
        for m in divisors_from_factors(factorint(n)):
            if m<=4*p+1 or m%2==0:
                continue
            q=(m-2*p-1)//2
            if not isprime(q):
                continue
            numerator=3*p*q+3*(p+q)+2
            a,rem=divmod(numerator,m)
            if not rem and 7<=a<=limit and a%4==3 and a%3!=0 and a+2<=p and gcd(a,p*q)==1:
                yield a,p,q


def completions(ratio,forbidden,cap):
    def visit(remaining,powers):
        if remaining < 1:
            return
        if remaining == 1:
            yield powers
            return
        den=remaining.denominator
        if gcd(den,forbidden)>1 or any(den%p==0 for p,b in powers):
            return
        requests=factorint(den)
        if any(pp*pp+pp+1>cap or pp**(2*((int(k)+1)//2))>cap for pp,k in requests.items()):
            return
        small=min(requests)
        p=int(small)
        if p==2:
            return
        base=p*p
        while base <= cap:
            block=(base*p-1)//(p-1)
            if block>cap:
                break
            left=den//gcd(den,base)
            if left%p:
                yield from visit(remaining*Fraction(base,block),powers+((p,base),))
            base*=p*p
    return list(visit(ratio,()))


def main():
    arg=argparse.ArgumentParser();arg.add_argument('limit',type=int);args=arg.parse_args()
    positive=completions(Fraction(13*31,9*25),1,31)
    assert positive==[((3,9),(5,25))]
    assert not completions(Fraction(13*31,9*25),1,30)
    rows=sorted(set(pairs(args.limit)))
    counts=Counter()
    for a,p,q in rows:
        s=2*a-3
        cap=(2*a*p*q+a-2)//(a-1)
        cores=completions(Fraction(s,a),p*q,cap)
        counts['all formal']+=1
        if cores:
            print('possible core',a,p,q,cores)
            counts['possible cores']+=len(cores)
    print('through',args.limit,sorted(counts.items()))
    from hashlib import sha256
    print('row sha256',sha256(''.join(f'{a} {p} {q}\n' for a,p,q in rows).encode()).hexdigest())
    print('synthetic strict-boundary controls',positive)


if __name__=='__main__':
    main()
