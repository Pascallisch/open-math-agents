"""Interval certificates and sorted twin recovery for Claude Duet checkpoint 8."""
from fractions import Fraction
from math import isqrt
from bisect import bisect_left, bisect_right


def divisors(n):
    return sorted({j for i in range(1,isqrt(n)+1) if n%i==0 for j in (i,n//i)})


def holes(ds):
    bits=1
    for value in ds: bits |= bits<<value
    return sum(ds)+1-bits.bit_count()


def verify_step(h,p,s):
    a=[(0,1),(3,s-3),(s-1,s)]
    raw=a+[(u+h,v+h) for u,v in a]
    if p<=s-5:
        # Consecutive long central intervals already cover the remainder to midpoint.
        start=3*p+3
        top=p*(s-3)+s-3
        assert 2*top >= h+s+p*s
        runs=[(u+p*z,v+p*z) for z in (0,1,3) for u,v in raw]
    elif p==s-2:
        # Consecutive z's cover each other's boundary holes.
        start=3*p+3
        top=p*(p-1)+s-3
        assert 2*top >= h+s+p*s
        runs=[(u+p*z,v+p*z) for z in (0,1,3) for u,v in raw]
    else:
        assert p>=s-4 and p!=s-2 and h>s
        miss=s-2
        assert not any(u+p*z <= miss <= v+p*z for u,v in raw for z in (0,1))
        return False
    merged=[]
    for u,v in sorted(runs):
        if u>=start: continue
        if merged and u<=merged[-1][1]+1: merged[-1]=(merged[-1][0],max(merged[-1][1],v))
        else: merged.append((u,v))
    assert len(merged)==2 and merged[0]==(0,1) and merged[1][0]==3 and merged[1][1]>=start-1
    return True


def main():
    # sieve enough for the bounded first-step scans
    limit = 150000
    sieve=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]: sieve[p*p::p]=bytes((limit-p*p)//p+1)
    primes=[i for i in range(11,limit) if sieve[i]]
    total=escapes=0; good=[]; bases=[]
    for mul in range(1,1202,2):
        h=105*mul
        ds=divisors(h); S=sum(ds); s=S-h
        if s<30 or s>=h or holes(ds[:-1])!=2:continue
        # In an odd divisor set 2 is missing; hence so is its reflection.
        bases.append((h,s))
        for p in primes[:bisect_right(primes,min(s+60,60_000_000//S-1))]:
            if h%p==0: continue
            ok=verify_step(h,p,s)
            if p<=s-5: total+=1; assert ok
            else:
                escapes+=1
                if ok:good.append((h,p))
    assert (len(bases),total,escapes,good)==(46,4299,26,[(315,307),(1365,1321)])
    print("bases, admissible steps, escaped steps, successful exceptions",len(bases),total,escapes,good)
    print("largest deficiency/s",max(Fraction(h-s,s) for h,s in bases))
    h=1365;p,q=1319,1321
    assert all(prime in primes for prime in (p,q))
    hq=h*q; ds=divisors(hq); s=sum(ds)-hq
    assert holes(divisors(h*p)[:-1])>2
    assert s<hq and holes(ds[:-1])==2
    assert verify_step(hq,p,s)
    print("increasing recovery",h,p,q,"first proper holes",holes(divisors(h*p)[:-1]),"after both",2)
    print("prime two invalidates literal Lemma D",315,2,2 in divisors(630)[:-1])
if __name__=="__main__":main()
