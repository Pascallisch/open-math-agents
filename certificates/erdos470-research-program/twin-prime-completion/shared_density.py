"""Sum the exact union of active output moduli over a superset of feasible supports."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
import json

cards=[json.loads(x) for x in Path(__file__).with_name('menu.jsonl').read_text().splitlines()]
owners={}
for p,f in cards:
    for q,e in f:owners.setdefault(q,set()).add(p)
ps=[p for p,_ in cards]
single={p:0 for p in ps}
shared={}
for q,which in owners.items():
    if q==1093:continue
    if len(which)==1: single[next(iter(which))]+=1
    else:shared[q]=which
assert set(shared)=={131,443,599} and len(owners)==121 and 1093 in owners
b=3**6*13*1471**4*8125931461**2
s=1093*14*sum(1471**j for j in range(5))*(8125931461**2+8125931461+1)
x=F(s,b)*prod(F(p,p-1) for p in ps)/F(1999,1000)-1
scale=10**7
budget=int(scale*(x-x*x/2+x**3/3))
cost={p:int(scale*(F(1,p)+F(1,2*p*p))) for p in ps}
assert x>0 and budget==71719

# The fraction for T over the common denominator 13^121 gains a
# factor 13 for each shared prime whose every owner was omitted.
# Expand each such factor as 1+12 times the all-omitted indicator.
total=0
for k in range(len(shared)+1):
    for qs in combinations(shared,k):
        forced=set().union(*(shared[q] for q in qs))
        capacity=budget-sum(cost[p] for p in forced)
        if capacity<0:continue
        ways=[13**sum(single[p] for p in forced)]+[0]*capacity
        for p in ps:
            if p in forced:continue
            w=cost[p]
            multiple=13**single[p]
            for j in range(capacity,w-1,-1):
                ways[j]+=multiple*ways[j-w]
        total+=12**k*sum(ways)
upper=F(48*total,13**len(owners))
print(upper)
print('Upper density in units of 1e-60, rounded upward:',-(-upper.numerator*10**60//upper.denominator))
