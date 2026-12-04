"""Independent exact base-three recursion for the first ray certificate."""
from functools import cache
from itertools import product
from math import prod

p, q, r = 129140227, 256572153302107, 225205396855537107298933866373
U = p*q*r
divisors=sorted(prod(d for d,b in zip((p,q,r),bits) if b) for bits in product((0,1),repeat=3))
assert divisors[:3]==[1,p,q] and divisors[3]>2*3**33

@cache
def two_rays(n):
    if n==0:return True
    if n<0:return False
    for digit in (0,1,p,p+1):
        if (n-digit)%3==0 and two_rays((n-digit)//3):
            return True
    return False

def all_rays(t):
    target=2*3**t
    options=[0]
    v=q
    while v<=target:
        options += [old+v for old in options if old+v<=target]
        v*=3
    return any(two_rays(target-d) for d in options)

ids=[[0,2,5,8,9,13,15,16,17,19,21,24,25,27,28,29,30,33],
     [0,1,2,4,5,6,7,9,10,13,14,15],[0,2]]
coins=[d*3**i for d,inds in zip((1,p,q),ids) for i in inds]
assert len(set(coins))==len(coins)==32 and sum(coins)==2*3**33
assert all((3**33*U)%c==0 for c in coins)
for t in range(34):
    assert all_rays(t)==(t==33)
print('all eight divisor rays audited through t=33; first representation at',33)
print('number of distinct coins',len(coins),'sum',sum(coins))
print('pair-of-rays cache entries',two_rays.cache_info().currsize)
