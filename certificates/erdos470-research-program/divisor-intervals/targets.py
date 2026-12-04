"""Exact low-prime masks and strict abundancy lower bounds, B=165, 3 not dividing U."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def representable(target, allowed):
    # Every divisor of 165 may enter singly. Additional selected primes have
    # no repetitions below target, and no pair product, by the bounds checked below.
    divisors=[1,3,5,11,15,33,55,165]
    weights=divisors+[q*d for q in allowed for d in divisors if q*d<=target]
    bits=1
    for w in sorted(weights):
        bits |= bits<<w
    return bool((bits>>target)&1)


def rank_floor(E, fixed):
    rate=Fraction(1)
    for q in fixed:
        rate*=Fraction(q,q-1)
    count=len(fixed)
    q=E
    while rate<=Fraction(55,48):
        q+=1
        if prime(q):
            rate*=Fraction(q,q-1)
            count+=1
    return count,q


if __name__=='__main__':
    B=165
    S=288
    # E is 6 mod 12 (σ(B) divisible by 12, BU an odd multiple of 3).
    possible=[e for e in range(S-B+1,B) if e%12==6 and gcd(e//6,3)==1]
    assert possible==[138,150]
    for e,expected in [(138,[61,113,131]),(150,[67,73,107,137])]:
        ps=[q for q in range(3,e+1) if prime(q) and B%q]
        survivors=[q for q in ps if not representable(e,[q])]
        assert survivors==expected
        assert 3*min(survivors)>e and min(survivors)**2>e and not representable(e,survivors)
        assert (55*(-7*(e//6))+(e//6))%48==0
        rows=[]
        for k in range(len(expected)+1):
            for fixed in combinations(expected,k):
                rank,last=rank_floor(e,fixed)
                rows.append(rank)
                print('E',e,'permitted exceptions used',fixed,'requires at least',rank,'tail primes')
        print('overall',e,min(rows),'no exceptional primes',rows[0],'residue U mod 48',(-7*(e//6))%48)
