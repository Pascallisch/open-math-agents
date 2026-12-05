"""Exact anchor and later-tail numerical thresholds."""
from math import isqrt
from fractions import Fraction as Q
H=906465;s=786975;d=H-s
qmin=786803; q=[x for x in range(786793,s+1) if all(x%i for i in range(2,isqrt(x)+1))]
assert len(q)==15 and min(q)==qmin
C0=H*qmin
assert Q(94,H)+Q(3,C0)<Q(95,H)
assert Q(s-190,H)>Q(2,3)
assert 1-Q(2*d+190,H)>0
for D,b in [(210,104),(1050,524)]:
    value=Q(D,2)*(1-Q(D,C0)-Q(190,H))
    assert b<value<b+1
    print('D≥',D,'forces tail rank at least',b+1,'exact rational lower bound',value)
print('normalized center margin ≥',Q(s-190,H))
umax=Q(210,C0)+Q(190,H)
assert umax<Q(1,105)
assert 1-umax>Q(99979,100000)
assert (1-umax)/(1-105*umax)+Q(1,C0)<Q(1023,1000)
print('minimal escape cluster is inside (0.99979 C, 1.023 C)')

assert Q(105*155*155,C0-155)<210
offsets=list(range(156,209,2))
assert len(offsets)==27
print('beyond-s first base at minimal escape has one of',len(offsets),'even offsets',offsets[0],offsets[-1])
from math import gcd
allowed=[a for a in offsets if gcd(H,a)==1]
assert allowed==[158,164,166,172,176,184,188,202,206,208]
Z={2,14,17,70,73,85,88,91}
# Independent direct seed proper-divisor bitset on the actual H.
ds={v for d0 in range(1,isqrt(H)+1) if H%d0==0 for v in (d0,H//d0)}-{H}
bits=1
for d0 in ds:bits|=bits<<d0
missing=[(a,t) for a in allowed for t in range(a-105,s+1,210) if not (bits>>t)&1]
assert missing==[(208,s-2)]
print('prime offsets after mandatory seed gcd filter:',allowed)
print('only exception in the first beyond-s repair:',missing)
assert (1+7493)//2==3747 and 3747%3==0 and 4032%3==0
print('exception has normalized excess divisible by 3, hence ineligible')
