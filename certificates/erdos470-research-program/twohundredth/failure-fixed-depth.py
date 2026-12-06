"""Independent recursive upper-cover extension to fixed positive tail depths."""
import runpy,sys
from math import prod
from fractions import Fraction
from collections import Counter
from functools import lru_cache

x=runpy.run_path(__file__.replace('failure-fixed-depth','early-failure-sieve'))
cap=int(sys.argv[1]) if len(sys.argv)>1 else 4
P, profiles=x['P'],x['profiles']
shifted_smooth=x['shifted_smooth'];L0=5000

def possible_primes(high):
    out=[]
    p2=2
    while p2<=high+1:
        p3=p2
        while p3<=high+1:
            p=p3-1
            if p>L0 and pow(2,p-1,p)==1 and pow(3,p-1,p)==1:out.append(p)
            p3*=3
        p2*=2
    return sorted(out)
possible_primes=lru_cache(None)(possible_primes)

def last(h,s,last,c,stats):
    # Derive a bound by doubling an integer end point until the
    # lower line has crossed the dyadic logarithm and cannot return.
    d=2*h-s
    first=max(last+1,s//d+1)
    if d*first-s>=c*((h*first+1).bit_length()+2):return ()
    extra=1
    while d*(first+extra)-s<c*((h*(first+extra)+1).bit_length()+2):
        extra*=2
    assert d>2*c/(first+extra)
    stats['last_nonempty_upper']+=1
    return [(q,d*q-s) for q in range(first,first+extra)
            if shifted_smooth(q) and pow(2,q-1,q)==1 and pow(3,q-1,q)==1 and
            d*q-s<c*((h*q+1).bit_length()+2)]

for t in range(int(sys.argv[2]) if len(sys.argv)>2 else 1,cap+1):
    stats=Counter();res=[]
    for mask,(g,D,holes,n) in profiles.items():
        ps=[p for j,p in enumerate(P) if int(mask)>>j&1]
        c=Fraction(1500*D,499)
        def rec(h,s,p,remaining,qs):
            stats[t-remaining]+=1
            d=2*h-s
            if remaining==1:
                res.extend((int(mask),qs+(q,),v) for q,v in last(h,s,p,c,stats))
                return
            # An alternate cutoff using a saturating multiplier exactly
            # at a modularly generated candidate is safe for all greater q.
            q=p+1
            while s*(q+1)**remaining>(2*h-d//2)*q**remaining:q*=2
            U=(p+1)**remaining
            assert (d//2)*U>c*((h*U+1).bit_length()+2)
            assert d//2>2*c/U
            for q1 in possible_primes(q-1):
                if q1<=p:continue
                if d*q1<=s:continue
                rec(h*q1,s*(q1+1),q1,remaining-1,qs+(q1,))
        rec(prod(ps),prod(p+1 for p in ps),L0,t,())
    print(t,dict(sorted(stats.items(),key=lambda p:str(p[0]))),len(res),res[:8],flush=True)
