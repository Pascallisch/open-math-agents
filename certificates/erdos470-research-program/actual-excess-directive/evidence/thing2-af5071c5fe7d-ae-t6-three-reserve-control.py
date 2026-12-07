#!/usr/bin/env python3
"""Thing 2: exact obstruction at one K and E; every singleton pair tested."""
from itertools import combinations
from math import gcd,prod

def D(x):return [d for d in range(1,x+1) if x%d==0]
def A(D):
    b={0}
    for d in D:b|={s+d for s in b}
    return b

x0,y0,z0=3,7,11
K=25
N=K*x0*y0*z0
E=sum(D(N))-2*N
assert (N,E)==(5775,354) and gcd(E,K)==1
assert all(sum(D(N//p))<2*(N//p) for p in [3,5,7,11])
digits=A(D(K))
assert digits=={0,1,5,6,25,26,30,31}
outside=D(N//K)[1:]
mixed={21,33,77}
cases={}
for x,y in combinations([3,7,11],2):
    row={}
    for h in outside:
        if h in (x,y):continue
        C={b for b in range(1,sum(D(K))+1) for k in digits for j in digits if b*(x+y)+h*k+j==E}
        assert not C&digits
        if h in mixed:row[h]=sorted(C)
    cases[x,y]=row
    print(x,y,row)
assert cases[3,11]=={21:[16,22],33:[9],77:[18]}
coins=[3,15,21,105,35,175]
assert len(coins)==len(set(coins)) and all(d<N and N%d==0 for d in coins)
assert sum(coins)==E
print('alternate pair 3,21; reserve 7; (B,k,j)=(6,30,0); coins=',sorted(coins))
