"""Finite support bounds and an independent all-even exponent-box audit."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt,prod
from pathlib import Path
import json

def prime(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))

@lru_cache(maxsize=10000)
def block(p,e):
    P=p**e
    return P,(p*P-1)//(p-1)

def verify_box(primes,stats,E=14,control=False):
    result=[]
    def check(cells):
        n=3;s=4;U=4;D=3
        for p,(e,open_) in zip(primes,cells):
            z,v=block(p,e)
            n*=z;s*=v
            U*=p if open_ else v
            D*=p-1 if open_ else z
        if s>=2*n:
            stats['superabundant_corners']+=1
            if s==2*n+E:
                result.append((n,s,[b for b,o in cells]))
                if not control:
                    rec=dict(N=n,sigma=s,factors=[(3,1)]+list(zip(primes,result[-1][2])))
                    Path(__file__).with_name('ALERT-AUDIT-E14-RANK5.json').write_text(json.dumps(rec))
                    raise RuntimeError(rec)
            if not control:assert min(s//block(p,e)[1] for p,(e,_) in zip(primes,cells))>E
            return
        if U<=2*D:
            stats['subabundant_envelopes']+=1
            return
        # Slice a material change to the lower index first. At any node this
        # compares the gain of increasing a single prime by two more powers.
        i=max((j for j,(e,o) in enumerate(cells) if o),key=lambda j: (2**256*(primes[j]+1))//(primes[j]**(cells[j][0]+2)))
        e,_=cells[i]
        stats['split_nodes']+=1
        stats['maximum_split_exponent']=max(stats['maximum_split_exponent'],e)
        check(cells[:i]+((e,False),)+cells[i+1:])
        check(cells[:i]+((e+2,True),)+cells[i+1:])
    check(tuple((2,True) for p in primes))
    return result

def main():
    # These exact inequalities use only positive even powers on 5,7,p.
    def min_index_above(p,b):
        n=3;s=4
        for prime0,e in [(5,b),(7,2),(p,2)]:
            z,v=block(prime0,e);n*=z;s*=v
        return s>2*n
    assert min_index_above(23,2) and min_index_above(31,4)
    # For p=29,31 with b=2 the limiting prefix gives final floors
    # strictly below 900 and 6750/23 respectively. For p>=37, t<1296.
    for p,Q,D in ((29,900,1),(31,6750,23)):
        A=4*31*7*p;B=3*25*6*(p-1)
        assert 2*B*D==Q*(2*B-A)
    assert 4*5*7*37*648==1295*3*4*6*36
    primes=[v for v in range(17,1296,2) if prime(v)]
    stats=Counter();supports=set()
    for p in primes:
        if p<29:continue
        for t in primes:
            if t<37 or t%3!=1 or t==p:continue
            if 35*p*t<=36*(p-1)*(t-1):continue
            if p==29 and t>=900 or p==31 and 23*t>=6750:continue
            supports.add(tuple(sorted((5,7,p,t))))
    c=(5,7,29,37);h=3*prod(p*p for p in c);s=4*prod(block(p,2)[1] for p in c);E=s-2*h
    assert E>0 and verify_box(c,Counter(),E,True)==[(h,s,[2]*4)]
    for support in sorted(supports):
        verify_box(support,stats)
    print(json.dumps(dict(supports=len(supports),counts=stats,control=dict(N=h,sigma=s,E=E,other_bases=c))))
if __name__=='__main__':main()
