"""Compare literal rational Euler products to the necessary rational threshold."""
from functools import cache
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import json
from pathlib import Path

d=Path(__file__).resolve().parent
cards=json.loads((d/'cards.json').read_text())
targets=json.loads((d/'ranks.json').read_text())['results']
limit=cards['cutoff']
B=9*313*17047**4*2159636974787**2
S=13*314*sum(17047**j for j in range(5))*sum(2159636974787**j for j in range(3))
objective=F(2*B-8,S)
fixed={19,53,101}
ban={p for p,q in cards['orders']}|{2,3,5,7,13,17,29,79,103}
def primes():
    live=[True]*limit
    for i in range(2,limit):
        if live[i]:
            for k in range(i+i,limit,i):live[k]=False
            yield i
eligible=[p for p in primes() if p not in ban and p%313!=1 and B%p and S%p]
bins=[[] for _ in range(4)]
for p in eligible:
    if p not in fixed:
        bins[int(p%53==1)+2*int(p%79==1)].append(p)
kmax=max(r['minimum'] for r in targets)
for group in bins:
    group.extend([limit]*kmax)

@cache
def first(t,n):
    assert n>=0
    return F(prod(bins[t][:n]),prod(p-1 for p in bins[t][:n]))

@cache
def optimistic(size,quota53,quota79,exact):
    if size<max(quota53,quota79,0):
        return F(0)
    if exact:
        return max(first(3,b)*first(1,quota53-b)*first(2,quota79-b)*first(0,size-quota53-quota79+b)
                   for b in range(max(0,quota53+quota79-size),min(quota53,quota79)+1))
    # Iterate how many belong to the intersection, then fill the exclusive
    # groups' mandatory places. Remaining positions may go into any other group.
    answer=F(0)
    for both in range(size+1):
        starts=(0,max(0,quota53-both),max(0,quota79-both))
        spare=size-both-sum(starts)
        if spare<0:continue
        terms=sorted(p for t,j in enumerate(starts) for p in bins[t][j:j+spare])[:spare]
        val=first(3,both)*prod(first(t,j) for t,j in enumerate(starts))*F(prod(terms),prod(p-1 for p in terms))
        answer=max(answer,val)
    return answer

def threshold(value,exponent):
    # Conservative real root rounded down, determined by integer powers.
    i=1
    while (2*i)**exponent<=value:i*=2
    j=2*i
    while j-i>1:
        m=(i+j)//2
        if m**exponent>value:j=m
        else:i=m
    return i

def exclusion(row):
    inc=set(row['present'])
    possible=[p for p in eligible if p in inc or p not in fixed]
    s,t=possible[:2]
    z=F(1,s**313)+F(1,t**313)+F(1,312*t**312)
    height=2/(S*z)
    n=row['minimum']-1
    tests=[threshold(height,n)]
    if row['strict']:tests.append(threshold(int(height)//2,2*(n-1)))
    factor=prod(F(p,p-1) for p in inc)
    for count in range(len(tests)+1):
        marks=[]
        for value in tests[:count]:
            choices=[(t,F(p,p-1),None) for t,g in enumerate(bins)
                     for p in [next((x for x in g if x>=value),max(limit,value))]]
            choices.extend((0,F(1),p) for p in inc if p>=value)
            marks.append(choices)
        upper=F(0)
        for assigned in product(*marks):
            fixed_marks=[p for t,v,p in assigned if p is not None]
            if len(set(fixed_marks))!=len(fixed_marks):continue
            free=[t for t,v,p in assigned if p is None]
            size=n-len(inc)-len(free)
            credit53=sum(t%2 for t in free)
            credit79=sum(t//2 for t in free)
            if row['strict']:
                aa=range(((0 if 53 in inc else 45)-credit53)%52,size+1,52)
                bb=range((5-credit79)%39,size+1,39)
            else:
                aa=[max(0,int(53 not in inc)-credit53)]
                bb=[max(0,1-credit79)]
            best=max((optimistic(size,i,j,row['strict']) for i,j in product(aa,bb)),default=0)
            upper=max(upper,best*factor*prod(v for t,v,p in assigned))
        if upper<objective:
            margin=(objective-upper)*10**9
            return count,margin.numerator//margin.denominator
    raise AssertionError(row)

if __name__=='__main__':
    for row in targets:
        m,gap=exclusion(row)
        print(row['present'],row['strict'],row['minimum'],m,gap)
