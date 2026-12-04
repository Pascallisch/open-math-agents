"""Check the claimed successive rectangles and two final supports using sieve-independent prime tests."""
from fractions import Fraction
from math import prod, isqrt
from bisect import bisect_left

v=3003**2
s=v-819
k=s-13
iv=Fraction(v+s,2*v)

def prime(n):
    return n>=3 and n%2 and all(n%j for j in range(3,isqrt(n)+1,2))

def first(n):
    while not prime(n):
        n+=1
    return n

primes=[p for p in range(9017001,9044000,2) if prime(p)]

def upper(low, smallest, count):
    idx=bisect_left(primes,smallest)
    seq=primes[idx:idx+count]
    assert len(seq)==count
    return iv*prod(Fraction(p,p-1) for p in [low]+seq)

def fits(p,r):
    J=lambda x:max(3,3*x-s-v)
    return (p<=k and r<=s+p-13 and v<=s+p+r-13 and
            r*J(p)<=p*s-13 and p*J(r)<=r*s-13)

def cap(ratio):
    assert ratio<1
    return (ratio.denominator-1)//(ratio.denominator-ratio.numerator)
low=first((s+v-13)//3+1)
for hi, nextlow in ((9036689,8979259),(9025517,9001417),(9025451,9001561)):
    assert upper(low,hi,409)>1 and upper(low,hi+1,409)<1
    cut=min(k,(hi*s-13)//(3*hi-v-s))
    assert first(cut+1)==nextlow
    # Each affine and bilinear inequality holds over the entire rectangle by its four corners.
    for p in (low,cut):
        for r in (low,hi):
            assert fits(p,r)
    low=nextlow
assert all(fits(p,r) for p in (low,k) for r in (k+1,9017606))
assert first(9017607)==9017627
low_case=cap(upper(low,9017627,408))
high_case=cap(upper(first(k+1),first(first(k+1)+1),408))
assert (low,low_case,high_case)==(9001561,14291887,14675016)
print('Least prime at least',low,'and greatest at most', max(low_case,high_case))
print('Upper bounds with and without the exceptional low prime:',low_case,high_case)
