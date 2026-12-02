"""Verify the small-support obstruction using exact rational upper abundancy bounds."""
from fractions import Fraction
from math import isqrt,prod

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def product_bound(primes):
    return prod(Fraction(p,p-1) for p in primes)

def minimal(gaps):
    primes=[]
    for p in range(3,200,2):
        if p in gaps or not prime(p):continue
        primes.append(p)
        if product_bound(primes)>2:return primes
    raise RuntimeError('insufficient prime table')

def verify():
    no3=minimal({3,7})
    no5=minimal({5,7})
    neither=minimal({3,5,7})
    assert (len(no3),len(no5),len(neither))==(11,5,27)
    primes=(3,11,13,17,19)
    cap=product_bound(primes)
    assert no5==list(primes)
    # Among all other five-base supports the largest product of Euler
    # bounds is attained by replacing the largest prime with the next.
    assert product_bound((3,11,13,17,23)) < 2
    # Only 13 is 1 mod 12 in the unique possible support.
    assert [p for p in primes if p%12==1]==[13]
    assert cap*(1-Fraction(1,3**5))<2
    assert cap*(1-Fraction(1,13**2))<2
    exponents=(6,2,5,2,2)
    n=prod(p**e for p,e in zip(primes,exponents))
    s=prod((p**(1+e)-1)//(p-1) for p,e in zip(primes,exponents))
    assert s-2*n==5497538664636
    print('least sizes from Euler bounds',len(no3),len(no5),len(neither))
    print('only five-prime support',primes,'upper ratio',cap)
    print('minimum required exponents',exponents,'prefix excess',s-2*n)

if __name__=='__main__':
    assert __debug__
    verify()
