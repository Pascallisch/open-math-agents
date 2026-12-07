"""Exact rational checks for the universal bounds used in the row extension."""
from fractions import Fraction as F

H = 7342932460058674499064847886545578558309897230761555231105065
g = 954
assert H > 10_000
assert (1+F(15,1951))**2*F(2,3) < 1
c = F(1,225)-F(2,1951)
assert c > 0 and c*10_000 > 1+F(g,10_000)
for d in (6,18,30):
    divisor = d//2
    assert H % divisor == 0 and H//divisor % 317 == 0 and H//divisor > 317
    assert H-d-2*g+1 > 0
    assert -d-1907 < -d
print('saturation, square reserve, and row-bridge constants checked at d=6,18,30')
