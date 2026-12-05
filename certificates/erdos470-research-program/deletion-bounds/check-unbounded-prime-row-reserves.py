from fractions import Fraction as F
from itertools import product
from math import isqrt,prod

def blocks(factors):
    return [sum(p**j for j in range(e+1)) for p,e in factors]

def subset(factors,limit):
    reachable=1
    mask=(1<<(limit+1))-1
    for exponents in product(*(range(e+1) for p,e in factors)):
        coin=prod(p**j for (p,_),j in zip(factors,exponents))
        if coin<=limit:
            reachable=(reachable | reachable<<coin)&mask
    return reachable

def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))

assert prime(307) and 1+17+17**2==307 and 1+5+25==31
assert F(462,289)<F(8,5)
assert F(32,25)*F(13,9)<F(32,17)
assert F(32,25)*F(3,2)<F(612,307)
assert F(32,25)<F(4,3)
for b,fresh,expected in ((3,(23,37),109544),(4,(37,41),234722)):
    tail=[(5,2),(31,1),*((p,1) for p in fresh)]
    full=[(3,b),*tail]
    M=prod(p**e for p,e in tail)
    N=3**b*M
    S=prod(blocks(tail))
    sigma=prod(blocks(full))
    excess=sigma-2*N
    assert excess>0 and excess*max(blocks(full))<sigma
    assert max(fresh)<=1+2*sum(3**j for j in range(b+1))
    low=excess-(S-M)
    first=(low+2)//3
    f=subset(tail,excess)
    g=subset([(3,b-1),*tail],excess//3)
    assert first==expected
    assert (f>>(excess-3*first))&1 and (g>>first)&1
    assert excess-3*first==S-M-1
    print(N,"primitive; E",excess,"M",M,"least 3-row reserve",first,"residual",excess-3*first)
print("fixed packets verified for every designated odd prime by the four cases")

full=[(3,3),(5,2),(17,1),(23,1)]
N=prod(p**a for p,a in full)
sigma=prod(blocks(full))
excess=sigma-2*N
assert N==263925 and excess==7830 and excess*max(blocks(full))<sigma
for q,reference in ((3,1406),(5,222)):
    unscaled=[(p,a) for p,a in full if p!=q]
    scaled=[(p,a-int(p==q)) for p,a in full]
    M=prod(p**a for p,a in unscaled)
    old_total=prod(blocks(unscaled))-M
    first=max(0,(excess-old_total+q-1)//q)
    f,g=subset(unscaled,excess),subset(scaled,excess//q)
    y=next(y for y in range(first,excess//q+1) if (f>>(excess-q*y))&1 and (g>>y)&1)
    assert y==reference
    print("simultaneous primitive control",N,"q",q,"least reserve",y,"unscaled remainder",excess-q*y)

seed=(1,3,5,9,15,25,27,45)
total=sum(seed)
reach=1
for c in seed:
    reach|=reach<<c
holes={2,7,11,22}
assert total==130 and {j for j in range(total+1) if not (reach>>j)&1}==holes|{total-j for j in holes}
for coin in (75,81,125):
    assert coin<=total-45
    reach|=reach<<coin
    total+=coin
    assert {j for j in range(total+1) if not (reach>>j)&1}==holes|{total-j for j in holes}
print("3,5 truncated seed and next three rows checked; after 125 four 5-columns supply ≥4d/3")
