"""Check the proper-divisor interval and all margins used for the exterior prime."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import json

def divisors(facts):
    return sorted(map(prod,product(*[[p**a for a in range(e+1)] for p,e in facts])))
def insert(intervals,coin):
    pieces=sorted(intervals+[(a+coin,b+coin) for a,b in intervals])
    merged=[]
    for a,b in pieces:
        if merged and a<=merged[-1][1]+1:
            merged[-1]=(merged[-1][0],max(merged[-1][1],b))
        else:merged.append((a,b))
    return merged
M=divisors([(3,6),(11,12),(13,1),(37,12)])
D=M[-1]
prop=M[:-1]
# Compute exact sums as unions of integer intervals until a stable middle exists.
blocks=[(0,0)]
total=0
for i,p in enumerate(prop):
    blocks=insert(blocks,p)
    total+=p
    if total>=100 and any(a<=36 and b>=total-36 for a,b in blocks):
        if i+1==len(prop) or total-71<prop[i+1]:continue
        if any(x>total+sum(prop[i+1:j])-71 for j,x in enumerate(prop[i+1:],i+1)):continue
        break
else:raise AssertionError('no interval cutoff')
hi=total-36
for p in prop[i+1:]:
    assert p<=hi-36+1
    hi+=p
assert hi==sum(prop)-36 and F(hi,sum(M))>F(9,20)
B=3**6*13*1471**4*8125931461**2
S=1093*14*sum(1471**j for j in range(5))*(8125931461**2+8125931461+1)
ps=[json.loads(x)[0] for x in Path(__file__).with_name('menu.jsonl').read_text().splitlines()]
upper=F(S,B)*prod(F(p,p-1) for p in ps)
threshold=F(1999,1000)
forced=[p for p in ps if upper*F(p-1,p)<threshold]
assert forced==[11,37,43,59,73,109]
assert 36*max(11**13,37**13,8125931461,*ps)<=hi-35
assert upper*F(2001,2000)<F(101,50)
assert (2-F(24,B))*F(2000,2001)>threshold
# For W>=B: if a new prime can reach sigma(A)>=2A-24, then
# q<= (2W+24)/96. Its bottom interval satisfies U>=9/20 * 1999/1000 * W.
# Verify 36*(2W+24)/96 <= (9/20)*(1999/1000)*W-35 on that whole ray.
slope=F(9,20)*threshold-F(72,96)
assert slope>0 and slope*B>35+F(36*24,96)
assert 1-2/(upper*F(2001,2000))<F(9,20)
print('proper divisors',len(prop),'exact initial coins',i+1,'seed [36,',total-36,']')
print('full interval [36,',hi,']','forced primes',forced)
print('1.999 margin, maximum prime, relative coverage, and scalar lifting inequalities passed')
