"""Check the physical endpoint menus and constants for the widening theorem."""
from fractions import Fraction
from math import prod

H = prod(p**e for p,e in ((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),
                          (1033,1),(1051,1),(1087,1),(1951,1),(68311,1),
                          (173592403,1),(88494327859513,1)))
g = 954
coins = [v for v in range(1,1952,2) if H%v == 0]
assert len(coins) == 22 and coins[-1] == 1951
C = {0}
for v in coins:
    C |= {v+s for s in C}
for kind in ('low', 'high'):
    prev = peak = 0
    t_values = range(1,g) if kind=='low' else range(g-1,-1,-1)
    for t in t_values:
        admissible = [z for z in range(prev+3)
                      if z in C and (t-z if kind=='low' else t+z) in C]
        assert admissible, (kind,t,prev)
        z = 0 if kind=='high' and t==0 else max(admissible)
        assert z in admissible and z-prev<=2
        prev = z
        peak = max(peak,z)
    assert peak == 309
    print(kind, 'all endpoint choices verified, maximum z', peak)
total = 0
for c in (1,3,5,7,9,15,21,35,45,63,105):
    assert c in coins and c <= 2+total
    total += c
assert total==309
for d in (6,18,30):
    assert 1951>=d+2*g and H>d+2*g+15*1951
    T=H//(d//2)
    assert H%(d//2)==0 and T%317==0 and T>317
    assert Fraction(4,3)*H<2*H-d
assert H**2>225*(H+g) and H>225
assert (Fraction(309,225)-1)*H**2>H+g
print('scaled coin bridges, exact constants and strict bounds checked')
for d,u in ((6,Fraction(7,4)),(18,Fraction(5,4)),(30,Fraction(8,7))):
    assert Fraction(d+1907,H//(d//2)) < Fraction(1,1000)
    assert (u-1)*(Fraction(d,2)+u-Fraction(1,1000))-2*u > 0
print('the three remaining first-prime bounds checked')
