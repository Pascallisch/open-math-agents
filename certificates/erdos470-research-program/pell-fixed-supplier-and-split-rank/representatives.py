"""Test complete divisor sums at the two new prime powers of the named B representative."""
import json
from math import isqrt
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
data=here if (here/'quartic48-seed-extreme-rough-100000.json').exists() else here.parent/'existence'
n=json.loads((data/'quartic48-seed-extreme-rough-100000.json').read_text())['controls'][1]['index']
u=21339984
t=u*u-5
def raw(f):
    size=int.from_bytes(f.read(4),'big',signed=True)
    assert size>0
    return int.from_bytes(f.read(size),'big')
with open(sys.argv[1],'rb') as f:
    d=raw(f)
    b=raw(f)
    assert not f.read(1)
def point(n,m):
    a,b0=(d%m)**2+1,(d%m)*(b%m)
    v,w=u,1
    while n:
        if n&1:
            v,w=(v*a+t*w*b0)%m,(v*b0+w*a)%m
        a,b0=(a*a+t*b0*b0)%m,2*a*b0%m
        n//=2
    assert (v*v-t*w*w-5)%m==0
    return v,w
for prime in (1377751,5134079):
    assert all(prime%j for j in range(2,isqrt(prime)+1))
    v,w=point(n,prime**2)
    assert w%prime==0 and w!=0 and t%prime!=0
    modulus=3*(prime**2+prime+1)
    x,y=point(n,modulus)
    rem=(6*x*x-8*x-12)%modulus
    assert rem!=0
    print('prime',prime,'y mod p^2',w,'Euler remainder',rem)
