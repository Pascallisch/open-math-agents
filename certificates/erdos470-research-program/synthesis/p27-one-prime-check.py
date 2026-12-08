#!/usr/bin/env python3
"""Exact arithmetic replay of reported P27 prefix and monotone floor endpoints."""
from fractions import Fraction
from math import prod
from sympy import isprime
H=7342932460058674499064847886545578558309897230761555231105065
sigH=14685864920117348851400778377823407739133798515858330806648832
x=88494327859513
blocks=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),
        (1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(x,1)]
assert all(isprime(p) for p,e in blocks)
assert prod(p**e for p,e in blocks)==H
assert prod((p**(e+1)-1)//(p-1) for p,e in blocks)==sigH
assert H%x==0 and sigH%(x+1)==0
V=H//x; S=sigH//(x+1); D=2*V*(x-1)-S*x
assert D>0 and S>0
floors=[]; values=[]
for b in (1,2,3):
    M=V*x**b
    sig=S*sum(x**j for j in range(b+1))
    d=2*M-sig
    assert d>6
    T=Fraction(2*M,d); q=1+sig//d
    assert q==T.numerator//T.denominator
    floors.append(q)
    values.append(T)
limit=Fraction(2*V*(x-1),D)
limitfloor=limit.numerator//limit.denominator
assert floors==[100088415977033525,100088415978312720,100088415978312720]
assert floors[0]%25==0 and floors[1]%2==0 and limitfloor==floors[1]
assert Fraction(floors[0]) < values[0] < Fraction(floors[0]+1)
assert Fraction(floors[1]) < values[1] < values[2] < limit
assert Fraction(floors[1]) <= values[1] < limit < Fraction(floors[1]+1)
print('b=1,2,3 floors:', *floors)
print('limit floor:',limitfloor,'; both distinct forced values composite')
print('T_b is increasing because y/(D*y+S) increases for positive D,S; endpoints trap every b>=2')
print('product and divisor sum independently recomputed; prime bases checked with sympy.isprime')
