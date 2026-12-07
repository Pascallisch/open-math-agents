"""Finite controls for the conditional d=18 square–singleton row lift."""
from math import prod
F=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1))
H=prod(p**a for p,a in F)
coins=[1,3,5,7,9,15,21,35,45,63,105,315,317]
t=0
for c in coins:
    assert H%c==0 and c<=6+t
    t+=c
assert t==941 and H%951==0 and H%1951==0
assert sum(coins+[951,1951])==3843
assert 7*(H-18-1908)>6*H
assert H-18-1908>1951*1926
assert 3843>1926 and 3843>954
assert H%9==0 and H//9>317 and (H//9)%317==0
print('PASS: d=18 square–singleton finite row controls')
