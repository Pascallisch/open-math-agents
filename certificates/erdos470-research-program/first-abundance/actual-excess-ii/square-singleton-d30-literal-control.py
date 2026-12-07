#!/usr/bin/env python3
"""Finite constants and literal divisors for the conditional (2,1) lift."""
from fractions import Fraction
from math import prod
H=prod(p**e for p,e in ((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)))
g=954; d=30; C=2*g+d
coins=[1,3,5,7,9,15,21,35,45,63,105,315,317,951]
s=0
for c in coins:
 assert H%c==0 and c<=10+s
 s+=c
assert s==1892 and H%1951==0 and s+1951==3843
assert Fraction(H-d-1908,H)>Fraction(10,13)
assert H-d-1908>1951*C
assert H>2*(d+1908) and H>1951
assert 3843>C>g and 1892>g
print('PASS: q² coin steps, qr literal coins and uniform size bounds')
