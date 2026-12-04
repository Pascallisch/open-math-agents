"""Exact controls for the support-gap proof with odd primes and arbitrary power order."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

counts=Counter()
for s in range(1,5):
    for bases in combinations((3,5,7,11,13,17,19),s):
        radical=prod(bases)
        M=2**(s+1)*(s+1)*radical
        for exps in product((1,2,4,9,20),repeat=s):
            blocks=sorted((p**e,p) for p,e in zip(bases,exps))
            factors=[Fraction(t*p-1,(p-1)*t) for t,p in blocks]
            index=prod(factors)
            h=1
            for j,(t,q) in enumerate(blocks):
                if t>=M*h:
                    saturated=prod(factors[:j])*prod(Fraction(r,r-1) for _,r in blocks[j:])
                    assert saturated!=2 and saturated.denominator<=radical*h
                    assert 0<=saturated-index<=Fraction(1,2*radical*h)
                    assert abs(index-2)>=Fraction(1,2*radical*h)
                    counts['cut']+=1
                    break
                h*=t
            else:
                assert h<=M**(2**s-1)
                counts['no cut']+=1
            assert index==2 or abs(index-2)>=Fraction(1,M**(2**s))
print(dict(sorted(counts.items())))
