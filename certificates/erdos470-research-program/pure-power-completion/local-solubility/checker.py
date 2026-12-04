"""Two small-prime checks on the excess-30 candidate, with no external packages."""
from math import prod

blocks = {3: 2, 313: 1, 17047: 4, 2159636974787: 2}
b = prod(p**e for p, e in blocks.items())
s = prod(sum(p**i for i in range(e+1)) for p, e in blocks.items())
for ell, expected in [(79, (50,11,39,[5],[])), (53,(23,45,52,[45],[0]))]:
    for x in range(ell):
        value = sum(pow(x,i,ell) for i in range(313)) % ell
        assert value == (313 % ell if x == 1 else 1)
    order = next(k for k in range(1,ell) if pow(313,k,ell)==1)
    def counts(target):
        return [k for k in range(order) if (s*pow(313,k,ell)-target)%ell==0]
    got = b%ell,s%ell,order,counts(2*b-8),counts(-8)
    assert got == expected
    print(ell, got)
