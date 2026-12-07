"""Exact height-box interval replay on every surviving small-core menu."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, prod
from pathlib import Path

rows = Path(__file__).with_name("multiple105-cores.out").read_text().splitlines()
assert rows.pop(0) == "bound 1000000000, odd multiples 4761905, raw deficiency six 315 1155 815634435"
tests = 0
for line in rows:
    _, A, _, k, _, *bases = line.split()
    A, k = int(A), int(k)
    bases = list(map(int, bases))
    assert len(bases) == 3 and sorted(set(bases)) == bases
    H = A + k//2
    for heights in product(range(1,6),repeat=3):
        factors = tuple(zip(bases,heights))
        W = prod(p**e for p,e in factors)
        def abundancy(p,e):
            return F(p**(e+1)-1,p**e*(p-1))
        index_lower = F(A-3,A)*prod(abundancy(p,e) for p,e in factors)
        index_upper = F(A-3,A)*prod(F(p,p-1) if e==5 else abundancy(p,e) for p,e in factors)
        assert 0 < index_lower <= index_upper < 1
        L, U = 1/(1-index_lower), 1/(1-index_upper)
        eta = F(H,A*W)
        assert 0 < eta < 1
        intervals = ((L-1/L-eta,U), (L*(1-eta), U if 5 in heights else L*(1-eta)))
        for lo,hi in intervals:
            assert lo <= hi
            assert floor(hi) < ceil(lo), (A,k,bases,heights,lo,hi)
            tests += 1
    print(A,k,bases,"all 250 terminal intervals contain no integer")
assert len(rows)==4 and tests==1000
