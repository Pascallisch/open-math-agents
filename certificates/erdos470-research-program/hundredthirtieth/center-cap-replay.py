"""Exact actual control for the newly joined sub-M/2 scale interval."""
from itertools import product
from math import prod,isqrt
def divisors(blocks):
    return sorted(prod(p**e for (p,_),e in zip(blocks,es))
                  for es in product(*(range(a+1) for _,a in blocks)))
def mask(ds):
    b=1
    for d in ds:b|=b<<d
    return b
def test(ds,F):
    s=sum(ds); b=mask(ds)
    h=((1<<(s+1))-1)^b
    c=((1<<(s-2*F+1))-1)<<F
    assert not h&c and not h&(h<<1) and not h&(h<<2)
    return s,h.bit_count()
blocks=((3,3),(5,1),(11,1))
M,p,F=1485,677,39
assert all(p%d for d in range(2,isqrt(p)+1))
s,h=test(divisors(blocks)[:-1],F)
W=s-2*F+1
assert W//2 < p < M/2
assert M-p<=W<p*2
u,v=test(divisors((*blocks,(p,1)))[:-1],F)
print("Actual gap-filler scale M,s,F,W,p:",M,s,F,W,p)
print("Before/after hole counts and new proper sum:",h,v,u)
