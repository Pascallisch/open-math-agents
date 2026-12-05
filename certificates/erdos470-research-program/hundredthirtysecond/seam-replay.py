"""Exact checks of strengthened 107 geometry, one-gap transfer and degree schedule."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

X=906465
assert Q(11*X,9*X-41265) < Q(123,100)
assert Q(3*X,X-41265) < Q(315,100)
assert Q(123,100)*Q(107,105)<Q(126,100)
assert Q(315,100)*Q(107,105)==Q(321,100)
assert 2*(Q(123,100)-1)*Q(107,105)<1-Q(393,X)
assert Q(199,100)*3*Q(99,100)/Q(126,100)**2>2
assert 2*Q(199,100)/Q(126,100)>2
ymin=X*(Q(99,100)*X)**3
fmax=Q(107,105)*X+92
assert 1-Q(210,X)-2*fmax/ymin > Q(999,1000)
assert ymin*(1-Q(210+630*210,X)) > 632*fmax
assert ymin/105 > 6*(fmax+210)
assert Q(418,X-210)+Q(1,3)<1
print('107-suffix constants and widened row margins: exact checks passed')

def sums(coins):
    a=1
    for d in coins: a|=a<<d
    return a
def isin(a,k):return (a>>k)&1
def vals(a,n):return [k for k in range(n+1) if isin(a,k)]
# Actual small-scale fixture, not a genuine D=210 precursor.
N=315
D=[d for d in range(1,N+1) if N%d==0]
base=vals(sums(D),sum(D))
assert max(b-a for a,b in zip(base,base[1:]))==6
v=vals(sums(D+[307]),sum(D)+307)
assert max(b-a for a,b in zip(v,v[1:]))<=5 and 314 in v
# Check gap localization combinatorially for all subsets of a six-coin menu.
for bits in range(1<<6):
    tail=[d for i,d in enumerate([3,5,7,9,11,13]) if bits>>i&1]
    S=sum(tail)
    B=vals(sums(tail),S)
    A=vals(sums([1]+tail),S+1)
    gaps={b:b-a for a,b in zip(A,A[1:])}
    for a,b in zip(B,B[1:]):
        if b-a>2: assert gaps[b]==b-a-1
print('Actual old seam cut and removed-coin gap transfer: checked')

boxes=[(2,1),(3,1),(2,2),(3,2),(2,3)]
for a,b in boxes:
    universe=set(product(range(a+1),range(b+1)))-{(a,b)}
    have={(0,0),(1,0),(0,1)}
    for degree in range(2,a+b):
        rows=sorted((x for x in universe-have if sum(x)==degree),reverse=True)
        assert len(rows) in (2,3)
        u,v=rows[:2]
        assert u[0]>=2
        assert v==(u[0]-1,u[1]+1)
        assert (u[0]-2,u[1]+1) in have
        if len(rows)==3:assert rows[2]==(v[0]-1,v[1]+1)
        have.update(rows)
    assert have==universe
print('All five exact lower-row degree schedules and required parents: checked')
