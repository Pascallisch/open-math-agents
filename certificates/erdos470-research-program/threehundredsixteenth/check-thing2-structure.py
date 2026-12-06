"""Literal threshold, conductor and balance-bound checks."""
from math import isqrt,prod
def prime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
for upper, expected, nxt, val in (
    (1091,[1063,1069,1087,1091],1093,29856371004283845),
    (1289,[1277,1279,1283,1289],1291,59842919079733755),
    (1481,[1453,1459,1471,1481],1483,102319967095389435),
    (4363,[4339,4349,4357,4363],4369,7947372789955306155)):
    p=[x for x in range(101,upper+1) if prime(x)]
    assert p[-4:]==expected and 105*211*prod(expected)==val
    if upper!=4363:
        assert next(x for x in range(upper+1,upper+30) if prime(x))==nxt
    print(upper,val)
assert 102319967095389435**2 < 36*3*10**32
cap=7947372789955306155
assert cap*13**12 < 3*10**32 < cap*13**14
assert 12*13**14+42<=cap<12*13**16+42
A=3*10**32
assert 2*(A+3)**2*(A+1)**3 > 486*10**160
assert min(p for p in range(101,150) if prime(p) and p%8==3)==107
assert min(p for p in range(101,150) if prime(p) and p%4==3)==103
assert 35*107==3745 and 35*103==3605
print("strict height implication, both order thresholds and cap-forced exponent check")
