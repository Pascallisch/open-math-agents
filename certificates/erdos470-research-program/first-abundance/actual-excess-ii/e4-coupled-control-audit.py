#!/usr/bin/env python3
"""Small physical seed for Terra I's coupled local E=4 screens."""
from math import gcd,isqrt,prod
ps=(31,10487,11831,20399)
for p in ps:
 assert p>=2 and all(p%d for d in range(2,isqrt(p)+1))
assert len(set(ps))==4
expected17=(14,15,16,16); expected7=(3,1,1,1); expected3=(1,2,2,2)
assert tuple(p%17 for p in ps)==expected17
assert tuple(p%7 for p in ps)==expected7
assert tuple(p%3 for p in ps)==expected3
assert all(p%8==7 for p in ps)
H=prod(p*p for p in ps); S=prod(p*p+p+1 for p in ps); D=2*H-S
assert (H,S,D)==(6155829581972582612254597249,6362266607073644297693523393,5949392556871520926815671105)
assert gcd(H,S)==1 and D>0 and H%3 and S%3==0
assert (H%119,D%119,H%24,S%24,D%24)==(2,17,1,9,17)
assert D%5==0 and (H-2)%5!=0 and (H-2)%D!=0
print('PASS: actual four-prime square; all coupled screens; D does not divide H−2')
