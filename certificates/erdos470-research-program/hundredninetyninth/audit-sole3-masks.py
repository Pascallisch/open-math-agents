"""Separate meet-in-the-middle verification of the exact 1,990 support masks."""
from bisect import bisect_left,bisect_right
from fractions import Fraction as Q
from math import prod
from pathlib import Path
import json
from sympy import isprime

p0=[2**a*3**b-1 for a in range(1,31) for b in range(22)]
p1=sorted(p for p in p0 if isprime(p))
small=[p for p in p1 if p<=5000]
r=3*(Q(1,2**30)+Q(1,3**22))
U=prod([Q(p+1,p) for p in p1 if p>5000])/(1-r)
assert U<Q(1201,1200)
def pal(P):
    rows=[(Q(1),0)]
    for i,p in enumerate(P):rows += [(u*Q(p+1,p),a|(1<<i)) for u,a in rows]
    return sorted(rows)
left=pal(small[:10]);right=pal(small[10:]); index=[x for x,m in right]
masks=[]
for value,i in left:
    lower=bisect_right(index,2/(U*value))
    upper=bisect_left(index,2/value)
    masks.extend(i|(j<<10) for _,j in right[lower:upper])
assert len(masks)==1990
f=Path(__file__).with_name('sole3-small-support-masks.json')
if f.exists():
    z=json.loads(f.read_text())
    assert z['palette']==small and z['remaining_deficient_masks']==sorted(masks)
print('independent half-mask replay',len(p1),len(small),len(left),len(right),len(masks))
