#!/usr/bin/env python3
from math import isqrt,gcd
H=105*89*97
D=sorted({x for d in range(1,isqrt(H)+1) if H%d==0 for x in (d,H//d)})
S=sum(D);s=S-H;bits=1
for d in D[:-1]:bits|=bits<<d
missing=((1<<(s+1))-1)^bits
found=[]
while missing:
 bit=missing&-missing;found.append(bit.bit_length()-1);missing-=bit
low=[2,14,17,70,73,85,88,91]
assert (H,S,s,gcd(H,S))==(906465,1693440,786975,105)
assert found==low+sorted(s-x for x in low)
assert all(b-a>1 for a,b in zip(found,found[1:]))
assert S%210==0 and 2*H%210==0
print('H sigma s gcd',H,S,s,gcd(H,S))
print('proper-sum gaps',found,'max-gap 2; all excesses on fresh extensions divisible by 210')
