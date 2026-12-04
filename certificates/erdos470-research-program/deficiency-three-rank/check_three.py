from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
def primes(lo, hi):
    return [p for p in range(lo,hi+1) if p>=2 and all(p%d for d in range(2,isqrt(p)+1))]
def saturated(s):
    return prod(Fraction(p,p-1) for p in s)
possible=primes(5,41)
first=possible[:6]
assert saturated(first)<2 and saturated(first+[41])<2
assert saturated((5,7,11,13,17,23,29))<2
surviving=[s for s in combinations(possible,7) if saturated(s)>2]
assert len(surviving)==4 and all(list(s[:6])==first for s in surviving)
assert 6 not in {i*i%31 for i in range(31)}
for support in surviving:
    exponents=[4 if p in (5,7,13,19) else 2 for p in support]
    n=prod(p**e for p,e in zip(support,exponents))
    sigma=prod(sum(p**i for i in range(e+1)) for p,e in zip(support,exponents))
    assert sigma>2*n
    print(support,'minimum excess',sigma-2*n)
