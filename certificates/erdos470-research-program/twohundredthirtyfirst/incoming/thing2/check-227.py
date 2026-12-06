"""Independently reconstruct the primary227 prefix envelope and audit receipts."""
from collections import Counter, defaultdict
from functools import cache
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
import json,re

data=Path(__file__).with_name('primary227-data')

@cache
def prime(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))

@cache
def geometric(p,a):
    return (p**(a+1)-1)//(p-1)

@cache
def ceiling(bases):
    # Base 105*13^a has sigma 208*13^a-16. If a prefix has
    # index >=2 or a fixed output hits an incompatible input, it is dropped.
    forbidden=prod(bases)*5*7*13
    def recur(floors,free,cursor):
        a=floors[0]
        if 0 not in free and gcd(208*13**a-16,prod(bases))!=1:
            return F(0)
        for i,p in enumerate(bases,1):
            if i not in free and gcd(geometric(p,floors[i]),forbidden//p)!=1:
                return F(0)
        lower=F(208*13**a-16,105*13**a)
        for i,p in enumerate(bases,1):
            lower*=F(geometric(p,floors[i]),p**floors[i])
        if lower>=2:return F(0)
        upper=F(208,105) if 0 in free else F(208*13**a-16,105*13**a)
        for i,p in enumerate(bases,1):
            upper*=F(p,p-1) if i in free else F(geometric(p,floors[i]),p**floors[i])
        if upper<2:return upper
        assert free
        i=min(free,key=lambda k:(k-cursor)%len(floors))
        nxt=(i+1)%len(floors)
        tail=list(floors);tail[i]+=2 if not i else 1
        return max(recur(floors,free-{i},nxt),recur(tuple(tail),free,nxt))
    return recur((2,)+(1,)*len(bases),set(range(len(bases)+1)),0)

def bound(bases):
    R=ceiling(bases)
    missing=5-len(bases)
    a=bases[-1]+2
    # Exact monotone comparison: R*(p/(p-1))^missing
    # >= 2-6/(17745*p^missing), a necessary condition for deficiency six.
    def possible(p):
        t=p**missing
        return R.numerator*17745*t*t >= (35490*t-6)*R.denominator*(p-1)**missing
    if not possible(a):return a-1
    b=2*a
    while possible(b):b*=2
    while b-a>1:
        mid=(b+a)//2
        if possible(mid):a=mid
        else:b=mid
    return a

got={}
for a in range(229,bound((227,))+1,2):
    if not prime(a):continue
    for b in range(a+2,bound((227,a))+1,2):
        if not prime(b):continue
        end=bound((227,a,b))
        if end>=b+2:got[a,b]=end
profile={}
for ln in (data/'rank13-227-profile.out').read_text().splitlines():
    if ln.startswith('DONE'):break
    a,b,c=map(int,ln.split())
    assert (a,b) not in profile
    profile[a,b]=c
assert got==profile and len(got)==8223

segments=defaultdict(lambda:defaultdict(list))
plan=[tuple(map(int,s.split())) for s in (data/'rank13-gmp-227-plan.txt').read_text().splitlines()]
raw=json.loads((data/'rank13-gmp-227-summary.json').read_text())
summary={tuple(row['row']):row for row in raw}
assert len(plan)==len(summary)==len(raw)==len(set(plan))==109
assert set(summary)==set(plan)
counts=Counter()
for a,b,c,d,x,y in plan:
    segments[a,b][c,d].append((x,y))
    row=(a,b,c,d,x,y)
    f=data/('rank13-gmp-227-s-'+'-'.join(map(str,row)))
    assert f.with_suffix('.done').read_text().strip()=='0'
    m=re.fullmatch(r'DONE 227 supports=(\d+) core_boxes=(\d+) solve_boxes=(\d+) ceiling_boxes=(\d+) hits=(\d+)',f.with_suffix('.out').read_text().strip())
    assert m
    z=dict(zip(('supports','core_boxes','solve_boxes','ceiling_boxes','hits'),map(int,m.groups())))
    assert summary[row]==dict(row=list(row),**z)
    counts.update(z)

def tiles(windows,start,stop):
    s=sorted(windows)
    assert s[0][0]==start and s[-1][1]==stop
    assert all(b==0 or a<=b for a,b in s)
    assert all(b+1==c for (_,b),(c,_) in zip(s,s[1:]))
tiles(segments,228,0)
for (a,b),blocks in segments.items():
    if blocks=={(0,0):[(0,0)]}:continue
    assert a==b
    tiles(blocks,a+2,0)
    for (c,d),windows in blocks.items():
        if windows==[(0,0)]:continue
        assert c==d and (a,c) in got
        tiles(windows,c+2,got[a,c])
assert counts['supports']==35872448 and counts['hits']==0
print(len(got), "independently regenerated prefix windows;",len(plan),
      "clean jobs and",counts['supports'],"reported supports; no rerun of the all-height traversal")
