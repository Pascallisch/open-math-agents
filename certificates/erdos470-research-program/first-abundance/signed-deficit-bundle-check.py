#!/usr/bin/env python3
"""Exact rational cutoffs in the signed-deficit bundle audit."""
from fractions import Fraction as F
B = F(500, 499)
X = 2*B
X3 = 3*B

def pair(C, m, delta):
    xmax = delta*B
    return F(C) / B >= m + (1 if delta == 2 else 2)

def triple(C, m):
    c=(F(C)-X)/(m-1)
    zlower=(F(C)-2*X)/(m-2)
    return zlower>B and 2*c+c*c/X>3*B

for C in (33, 219, 4449):
    p2=max(m for m in range(2, 10000) if pair(C,m,2))
    p3=max(m for m in range(2, 10000) if pair(C,m,3))
    t=max(m for m in range(4, 10000) if triple(C,m))
    c=(F(C)-X)/(t-1)
    cn=(F(C)-X)/t
    print('C', C, 'pair Δ2',p2,'pair Δ3',p3,'triple Δ3',t)
    print('triple boundary and next:', 2*c+c*c/X, 2*cn+cn*cn/X)
assert max(m for m in range(2, 10000) if pair(33,m,2)) == 31
assert max(m for m in range(4, 10000) if triple(4449,m)) == 3819
