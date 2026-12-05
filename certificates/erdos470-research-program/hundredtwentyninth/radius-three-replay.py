"""Actual endpoint replay and independent abstract ordinary row controls."""
from itertools import product
from math import prod

def row_mask(coins):
    b=1
    for d in coins:b|=b<<d
    return b

M,p=315,307
old=sorted(prod(q**e for q,e in zip((3,5,7),es)) for es in product(range(3),range(2),range(2)))
assert sum(old)==2*M-6 and p==M-8 and old[-1]==M
for a in (1,2):
    coins=[d*p**j for j in range(a) for d in old]+[d*p**a for d in old[:-1]]
    K=sum(coins)
    B=row_mask(coins)
    assert (((1<<(K+1))-1)^B)==(1<<2)|(1<<(K-2))
    print("Actual end prime p, exponent, proper sum, two holes:",p,a,K,(2,K-2))
# Abstract A for the radius-three core, without claiming realization of M.
for m in range(9,40,2):
    s=3*m-6;M=s+6
    allowed=[d for d in range(s+1) if d not in (2,s-2)]
    A=sum(1<<d for d in allowed)
    for p in (11,s-6,s-2):
        if p>s-2 or p<11 or p%2==0:continue
        B=A
        K=s
        for a in (1,2):
            P=p**a
            full=B | (B<<(M*(P//p)))
            B=0
            for d in allowed:B|=full<<(d*P)
            K+=M*(P//p)+P*s
            assert (((1<<(K+1))-1)^B)==(1<<2)|(1<<(K-2))
print("Abstract endpoint and generic radius controls: PASS")
