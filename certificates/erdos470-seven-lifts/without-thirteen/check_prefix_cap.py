"""Verify that an odd weird seven-prime number coprime to 5, 7 and 13 has a bounded largest prime."""
from fractions import Fraction as F
from functools import cache
from math import prod
from pathlib import Path
import json

@cache
def value(p,a):
    if a is None:
        return F(p,p-1)
    return F(sum(p**j for j in range(a+1)),p**a)
w=Path(__file__).resolve().parent
data=json.loads((w/'prefix-cores.json').read_text()); ps=(3,11,17,19,23,29)
assert tuple(data['primes'])==ps
limit=F(data['max_index'])
cores=[]
for record in data['cores']:
    v=tuple(record['e']);assert len(v)==6 and all(a>=1 for a in v)
    n=prod(p**a for p,a in zip(ps,v));sigma=prod((p**(a+1)-1)//(p-1) for p,a in zip(ps,v))
    om=record['omit']
    assert sum(om)==sigma-2*n and len(om)==len(set(om)) and all(0<d<n and n%d==0 for d in om)
    cores.append(v)
closed=0
def verify(upper):
    global closed
    ceiling=prod(value(p,a) for p,a in zip(ps,upper))
    if ceiling<=limit:
        closed+=1
        return
    eligible=[c for c in cores if all(a is None or b<=a for a,b in zip(upper,c))]
    assert eligible,upper
    v=max(eligible,key=lambda r:(sum(r),r))
    # Points not above v fail at least one coordinate. Overlaps are allowed.
    for i,a in enumerate(v):
        if a>1:
            caps=list(upper);caps[i]=a-1
            visit(tuple(caps))
@cache
def visit(upper):
    verify(upper)
visit((None,)*6)
other=prod(value(p,None) for p in (3,11,17,19,23,31))
bound=2/(2-max(other,limit));assert str(bound)==data['claimed_q_strict']
print('certified six-prime divisors',len(cores),'checked upper boxes',visit.cache_info().currsize,'upper-index leaves',closed)
print('any admissible largest prime must be strictly below',str(bound),'largest integer', (bound.numerator-1)//bound.denominator)
