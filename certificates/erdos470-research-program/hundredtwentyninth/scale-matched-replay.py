"""Exact actual larger-radius control for the scale-matched fold."""
from itertools import product
from math import isqrt,prod

def ds(blocks):
    return sorted(prod(p**e for (p,_),e in zip(blocks,es))
                  for es in product(*(range(a+1) for _,a in blocks)))

def verify(blocks,F):
    d=ds(blocks)
    b=1
    for z in d[:-1]:b|=b<<z
    s=sum(d[:-1])
    center=((1<<(s-2*F+1))-1)<<F
    assert center&~b==0
    h=((1<<(s+1))-1)^b
    assert h&(h<<1)==0 and h&(h<<2)==0
    return s,h.bit_count()

blocks=((3,3),(5,1),(11,1))
M=1485
p=1009
F=39
assert all(p%i for i in range(2,isqrt(p)+1))
s,h=verify(blocks,F)
assert M<=2*p<=2*M and p<=s-2*F+1
u,newh=verify((*blocks,(p,1)),F)
print("Scale-matched actual M, p, retained F:",M,p,F)
print("Old and new proper sums and hole counts:",s,h,u,newh)
