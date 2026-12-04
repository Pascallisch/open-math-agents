"""Exact prime packing for a repaired pair straddling the 3003² single-prime cutoff."""
from bisect import bisect_left
from fractions import Fraction
from math import isqrt,prod
import json

V=3003**2
S=2*V-819
s=S-V
K=s-13


def primes(lo,hi):
    small=[p for p in range(2,isqrt(hi)+1)
           if all(p%d for d in range(2,isqrt(p)+1))]
    use=bytearray([1])*(hi-lo+1)
    for p in small:
        n=max(p*p,-(-lo//p)*p)
        if n<=hi:
            use[n-lo::p]=bytes((hi-n)//p+1)
    return [n+lo for n,x in enumerate(use) if x]


def run():
    low=primes((S-13)//3+1,(S-13)//3+200)[0]
    ps=primes(8950000,9075000)
    terms=[Fraction(p,p-1) for p in ps]
    first=bisect_left(ps,K+1)
    assert low==6011741 and ps[first]==9017189 and ps[first+407]==9023489
    old=Fraction(S,2*V)*Fraction(low,low-1)*prod(terms[first:first+408])
    old_cap=1/(1-old)
    assert int(old_cap)==79216035
    records=[]
    while True:
        def index(i):
            return Fraction(S,2*V)*Fraction(low,low-1)*prod(terms[i:i+409])
        left=first
        right=bisect_left(ps,9045000)
        assert index(left)>1>index(right)
        while right-left>1:
            mid=(left+right)//2
            if index(mid)>1:
                left=mid
            else:
                right=mid
        r=ps[left]
        p=min(K,(r*s-13)//(3*r-V-s))
        # Verify the two worst-case corners and all trivial 3-valued branches.
        assert r<=s+low-13 and s+low+low-13>=V
        assert r*(3*p-V-s)<=p*s-13
        assert p*(3*r-V-s)<=r*s-13
        assert 3*r<=low*s-13 and 3*p<=low*s-13
        new_low=ps[bisect_left(ps,p+1)]
        assert new_low>=low
        records.append(dict(prior_lower=low,largest_second=r,first_impossible_second=ps[right],
                            repaired_through=p,next_prime=new_low))
        if new_low==low:
            break
        low=new_low
    rest=Fraction(S,2*V)*Fraction(low,low-1)*prod(terms[first:first+408])
    cap=1/(1-rest)
    assert rest<1 and int(cap)==14733391 and low==9001561
    # If there is an exceptional prime at or below K, its next prime cannot be
    # in this whole interval, including when the first prime is as large as K.
    uniform=min(s+low-13,(K*(V+s)-13)//(3*K-s),(K*s-13)//(3*K-V-s))
    second=bisect_left(ps,uniform+1)
    assert (uniform,ps[second])==(9017606,9017627)
    all_high=Fraction(S,2*V)*prod(terms[first:first+409])
    with_low=Fraction(S,2*V)*Fraction(low,low-1)*prod(terms[second:second+408])
    assert with_low<all_high<1
    improved=1/(1-all_high)
    assert int(improved)==14675016
    return dict(steps=records,first_fresh_prime_at_least=low,
                all_fresh_primes_at_most=int(improved),old_cap=int(old_cap),
                elementary_cap=int(cap),exceptional_second_minimum=ps[second],
                exceptional_cap=int(1/(1-with_low)),cap_millionth_floor=int(improved*10**6),
                minimum_digits=len(str(V*low*prod(ps[first:first+409]))))


if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':')))
