#!/usr/bin/env python3
"""Finite controls for the conditional d=30 singleton divisor-row proof."""
from math import prod
from fractions import Fraction
F=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1))
H=prod(p**a for p,a in F)
g=954; d=30; C=2*g+d
coins=[1,3,5,7,9,15,21,35,45,63,105,315,317,951]
assert all(H%c==0 for c in coins+[1951])
t=0
for c in coins:
 assert c<=10+t
 t+=c
assert t==1892
assert sum(coins+[1951])==3843 and C==1938
# Uniform P>=H bounds used to replace q and r by their wide-branch bounds.
assert H%15==0 and (H//15)%317==0 and H//15>317
assert Fraction(H-d-1907,H)>Fraction(10,13)
assert Fraction(H-d-1908,H)>Fraction(1,2)
assert H-d-1908>1951*C
assert H>2*(d+1908)
assert 3843>C and 3843>g and C>g
print('PASS: literal divisor bank, all coin shifts and fixed-H inequalities')
