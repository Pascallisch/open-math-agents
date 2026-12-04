"""Check Duet's 1155 corollary and use scaled divisor coins to audit the three-block sample."""
from math import gcd,prod,isqrt
from itertools import combinations
from fractions import Fraction

h=1155
ds=[x for x in range(1,h+1) if h%x==0]
def choices(items,limit):
    bits=1;mask=(1<<(limit+1))-1
    for d in items:
        if d<=limit:bits=(bits|bits<<d)&mask
    return bits
seed=choices(ds,2304)
assert sum(ds)==2304 and all(seed>>e&1 for e in range(6,2305,12))
assert [n for n in range(2305) if not (seed>>n&1)]==[2,1147,1150,1151,1152,1153,1154,1157,2302]
def sigma_squarefree(fs):return prod(p+1 for p in fs)
assert sigma_squarefree([3,5,7,11,383])-2*1155*383==6
print('Checked the 1155 seed and the small-E edge case N=442365, E=6 and c_E=15.')
c=1155*577;sigma=2304*578;s=sigma-c
assert (c,s)==(666435,665277)
assert Fraction(s+1,s)**578 <= Fraction(2*c,sigma)
assert Fraction(s+1,s)**579 > Fraction(2*c,sigma)
print('At least 579 primes outside c=666435 by the uniform bound.')

# Reproduce the stated loops. The pair deficiency must be strictly positive.
# For composite blocks, E here is the excess of just the selected eight layers.
# Within these bounds append the underlying distinct scaled 1155 divisors directly.
cap=200000;tested=heavy=0
for a in range(385,1200,2):
    if gcd(a,h)>1:continue
    C=384*(a+1)
    asc=385*a-C
    if asc<=0:continue
    # For c>b we require C*(b+1)^2>385*a*b*b. This produces a finite b bound.
    bmax=(C+isqrt(C*(C+asc)))//asc
    for b in range(a+2,min(999999,bmax)+1,2):
        if gcd(b,h*a)>1:continue
        base=C*(b+1)
        delta=385*a*b-base
        if delta<=0:continue
        low=max(b+2,-(-(base-cap//6)//delta));high=(base-1)//delta
        for t in range(low|1,high+1,2):
            if gcd(t,h*a*b)>1:continue
            e=6*(base-delta*t)
            assert 0<e<=cap and e%12==6
            tested+=1
            if e<=2304:
                assert seed>>e&1
                continue
            heavy+=1
            mult=(1,a,b,t,a*b,a*t,b*t,a*b*t)
            coins=[v*d for v in mult for d in ds if v*d<=e and not (v==a*b*t and d==h)]
            assert len(coins)==len(set(coins)) and choices(sorted(coins),e)>>e&1
assert tested==20954
print('Verified all',tested,'triples in the published range with',heavy,'direct layer computations at E>2304.')
