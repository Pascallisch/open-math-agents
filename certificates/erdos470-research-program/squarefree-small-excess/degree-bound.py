"""Disjoint pairs of incompatible squarefree prime factors and exact product bounds."""
from math import isqrt,prod
def primes(limit):
    mask=bytearray([1])*(limit+1)
    for i in range(2,isqrt(limit)+1):
        if mask[i]:
            mask[i*i::i]=bytes(len(mask[i*i::i]))
    return [i for i in range(7,limit+1,6) if mask[i]]
P=primes(3000000)
used=set()
pairs=[]
for q in P:
    if q>2000:break
    for p in P:
        if p>=q:break
        if p not in used and q not in used and (q+1)%p==0:
            pairs.append((p,q))
            used.update([p,q])
            break
forbidden={q for _,q in pairs}
allowed=[p for p in P if p not in forbidden]
def product(xs):
    if len(xs)<128:return prod(xs)
    m=len(xs)//2
    return product(xs[:m])*product(xs[m:])
def ratio_exceeds(n,a,b):
    arr=allowed[:n]
    return b*product([p+1 for p in arr])>a*product(arr)
for a,b in [(17,12),(2,1)]:
    lo,hi=0,1
    while not ratio_exceeds(hi,a,b):
        lo,hi=hi,2*hi
        assert hi<=len(allowed)
    while hi>lo+1:
        mid=(lo+hi)//2
        if ratio_exceeds(mid,a,b):hi=mid
        else:lo=mid
    print('target',a,b,'minimum count',hi,'last allowed prime',allowed[hi-1])
print('pairs',pairs)
