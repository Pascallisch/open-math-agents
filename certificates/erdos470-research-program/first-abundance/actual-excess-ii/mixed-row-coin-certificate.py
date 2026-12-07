#!/usr/bin/env python3
"""Single physical control, exact raw divisor rows and bounded coin filter."""
from bisect import bisect_left
from math import gcd, prod

FA = [(7,1),(43,1),(67,1),(79,1),(109,1)]
FB = [(3,4),(19,1),(31,1),(73,1),(103,1)]
def divisors(fs):
    ds = [1]
    for p,e in fs:
        ds = [d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)
A = prod(p**e for p,e in FA); B = prod(p**e for p,e in FB)
DA, DB = divisors(FA), divisors(FB)
N=A*B; E=sum(DA)*sum(DB)-2*N
P=sum(DA)+sum(DB)-1
assert (A,B,N,E,P)==(173658037,358723971,62295300628704927,944348085822146,806615039)
assert gcd(A,B)==1
for p,e in FA+FB:
    assert sum(d for d in DA)*sum(d for d in DB)//sum(p**j for j in range(e+1))*sum(p**j for j in range(e)) < 2*(N//p)
# Unique mixed proper divisors no larger than target.
C=sorted(x*y for x in DA[1:] for y in DB[1:] if x*y<=E and x*y<N)
assert len(C)==2438 and len(C)==len(set(C))
assert not any(E-P<=x<=E for x in C)
for i,x in enumerate(C):
    j=bisect_left(C,E-P-x,i+1)
    assert j==len(C) or x+C[j]>E
for i,x in enumerate(C):
    for j in range(i+1,len(C)):
        y=C[j]
        if x+2*y>=E: break
        k=bisect_left(C,E-P-x-y,j+1)
        assert k==len(C) or x+y+C[k]>E
# One A-row: all 23 entries b are actual B-divisors greater than 1.
a=1593193
bs=[19,73,513,5913,112347,258633,609039,699267,1160919,1285749,1638009,2097801,3482757,3857247,4428691,4914027,6293403,11571741,13286073,18880209,39858219,119574657,358723971]
pure=[7,469,18880209]
coins=[a*b for b in bs]+pure
assert A%a==0 and a>1 and all(B%b==0 and b>1 for b in bs)
assert all((A%d==0 or B%d==0) for d in pure)
assert len(coins)==len(set(coins)) and all(N%d==0 and d<N for d in coins)
assert sum(coins)==E
# Prior frozen 8-mixed-coin witness, plus two pure coins.
prior=[929780606398581,14065319627163,492262290723,9832393287,64986717,123291,2289,63,31,1]
assert len(prior)==len(set(prior)) and sum(prior)==E
assert all(N%d==0 and d<N for d in prior)
assert sum(gcd(d,A)>1 and gcd(d,B)>1 for d in prior)==8
print('N',N,'E',E,'pure cap',P,'mixed candidates',len(C))
print('one-to-three mixed divisors impossible; archived witness uses eight')
print('one A-row witness:',len(bs),'mixed coins plus',pure,'row',a)
