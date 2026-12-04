"""Exact upper bound on the fraction of reduced classes available to an exterior prime."""
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
import json

data=[json.loads(x) for x in Path(__file__).with_name('menu.jsonl').read_text().splitlines()]
count=Counter(q for p,fs in data for q,e in fs)
B=3**6*13*1471**4*8125931461**2
S=1093*14*sum(1471**j for j in range(5))*(8125931461**2+8125931461+1)
scale=10**6
cap=int(scale*(Fraction(S,B)*prod(Fraction(p,p-1) for p,_ in data)/Fraction(1999,1000)-1))+1
assert 1093 in count and S%1093==0
private={p:[q for q,e in fs if q!=1093 and count[q]==1] for p,fs in data}
assert all(private.values())
assert all((q-1)%26==0 and S%q and B%q for qs in private.values() for q in qs)
used=sum(map(len,private.values()))
# At a fixed support, selection costs m private order-thirteen constraints.
# Take denominator 13^(1+used) for all supports, including the old output 1093.
totals=[1]+[0]*cap
for p,primes in private.items():
    weight=scale//p
    multiple=13**len(primes)
    for i in range(cap,weight-1,-1):
        totals[i]+=multiple*totals[i-weight]
fraction=Fraction(4*12*sum(totals),13**(1+used))
assert fraction<Fraction(1452,10**55)
print('mandatory output 1093, private outputs',used,'budget',cap)
print('bound',fraction)
print('reciprocal exceeds',fraction.denominator//fraction.numerator)
print('all densities are relative to primes outside the finite set of output divisors')
