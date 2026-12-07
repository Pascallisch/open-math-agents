#!/usr/bin/env python3
"""Exact physical E=6 control and independent row-occupancy certificate."""
from collections import Counter
from math import prod

def sigma_list(factors):
    d=[1]
    for p,e in factors:
        d=[x*p**j for x in d for j in range(e+1)]
    return sorted(d)
def subsets(coin):
    c=Counter({0:1})
    for d in coin:
        new=c.copy()
        for x,n in c.items(): new[x+d]+=n
        c=new
    return c
for factors in [[(3,2),(5,1),(7,1),(103,1)],[(3,1),(5,2),(7,1),(17,1)]]:
    ds=sigma_list(factors); N=max(ds);E=sum(ds)-2*N
    assert E==6 and len(ds)==24
    for p,e in factors:
        assert sum(d for d in ds if (N//p)%d==0)<2*(N//p)
    coins=[d for d in ds if d<=E]
    assert coins==[1,3,5]
    f=subsets(coins)
    assert {x:f[x] for x in range(E+1)}=={0:1,1:1,2:0,3:1,4:1,5:1,6:1}
    assert f[E]==1
    print('N',N,'E',E,'usable',coins,'coefficients',[f[x] for x in range(E+1)],'global subsets',2**23)
# Physical split 32445=9*3605. Disjoint A valuation rows 1 and 3.
F=subsets([1,5]);G=subsets([3]); E=6; lo=5;hi=6
left={x for x in range(lo,hi+1) if F[x]}
right={x for x in range(lo,hi+1) if G[E-x]}
assert left=={5,6} and right=={6} and len(left)+len(right)>hi-lo+1
assert F[6]*G[0]+F[5]*G[1]==1
print('row interval',lo,hi,'left',sorted(left),'complement',sorted(right),'unique witness 1+5')
