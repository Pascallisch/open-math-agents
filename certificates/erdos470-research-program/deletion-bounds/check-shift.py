"""Give and verify the shifted four-row representation on an odd primitive input."""
from itertools import chain
from math import isqrt
from pathlib import Path
import json
import runpy
lib=runpy.run_path(str(Path(__file__).with_name('check-transfer.py')))
divs,subset,bits=[lib[k] for k in ('divisors','subset','bit_coverage')]
B,r,q=315,107,1399
N=B*r*q
ds=divs(B)
S=sum(ds)
d=2*B-S
j=d*r-S
h=S+1-bits(ds).bit_count()
assert len(divs(r))==len(divs(q))==2
assert (S,d,j,h)==(624,6,18,9)
assert (j+3*h)*q<r*(S+1)
assert all(sum(divs(N//p))<2*(N//p) for p in (3,5,7,r,q))
assert sum(divs(N))>2*N
for k in range(j,j+3*h+1):
    y,x=divmod(k*q,r)
    coeffs=(x,y,d*r-k)
    rows=[subset(ds,v) for v in coeffs]
    if all(isinstance(z,list) for z in rows):
        rows.append(ds[:-1])
        coins=sorted(chain.from_iterable([v*c for v in row] for c,row in zip((1,r,q,r*q),rows)))
        assert sum(coins)==N and len(coins)==len(set(coins))
        assert all(0<c<N and N%c==0 for c in coins)
        print(json.dumps(dict(N=N,k=k,coefficients=coeffs,proper_divisors=coins),indent=2))
        break
else:
    raise AssertionError('missing certificate')
