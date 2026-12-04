"""Exact arithmetic, full sieve, inclusive diameter test and integer digit bounds."""
from math import isqrt,gcd
from bisect import bisect_right
from fractions import Fraction
v=3003**2
s=v-819
k=s-13
hi=2*k
sieve=bytearray(b'\1')*(hi+1)
sieve[:2]=b'\0\0'
for p in range(2,isqrt(hi)+1):
    if sieve[p]:
        sieve[p*p::p]=bytes((hi-p*p)//p+1)
ps=[p for p in range((k+1)|1,hi+1,2) if sieve[p]]
def max_window(diameter):
    left=0
    width=0
    endpoints=None
    for right,p in enumerate(ps):
        while ps[left]<p-diameter:
            left+=1
        if right-left+1>width:
            width=right-left+1
            endpoints=ps[left],p
    return width,endpoints
assert len(ps)==549884
peak,pair=max_window(831)
assert peak==74
assert max(bisect_right(ps,p+831)-i for i,p in enumerate(ps))==peak
assert 193>4*sum(gcd(j,210)==1 for j in range(210))
assert v-k==832 and 12*k-832>8*k and 39*k>v+13
assert 3*s>2*v and s//819==11010 and hi==18034354
print('Exact prime count:',len(ps),'largest count in diameter 831:',peak,'first extremal endpoints:',pair)
for t in (2,216,334):
    anchors=409-t
    c=(s//819)*(k+1)**anchors
    product=v*(k+1)**anchors*(c+1)**2
    def digits(n):
        d=n.bit_length()*30103//100000+1
        while n<10**(d-1):
            d-=1
        while n>=10**d:
            d+=1
        return d
    print('Number above cutoff, anchor count, lower digits per large prime, lower digits of N:',t,anchors,digits(c),digits(product))
    assert digits(c)=={2:2835,216:1347,334:526}[t]
    if t==2:
        assert digits(product)==8508
