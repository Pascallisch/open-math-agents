"""Fixed core control for the conditional deficiency-six physical gap."""
from math import prod
F=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1))
H=prod(p**a for p,a in F)
expected=[1,3,5,7,9,15,21,35,45,63,105,315]
assert [d for d in range(1,316) if H%d==0]==expected
assert sum(expected[:-1])==309
assert H%3==0 and H//3>317 and (H//3)%317==0
assert min(p for p,_ in F if p>7)>315
print('PASS: fixed-core 309 to 315 literal gap')
