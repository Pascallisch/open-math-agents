"""Give a short primality proof for t=4w-1, given a primality proof for w."""
from pathlib import Path
from math import gcd, isqrt
import json
data=json.loads(Path(__file__).with_name('norm-five-seed.json').read_text())
t,w=data['t'],data['w']
assert t==4*w-1 and w-1>isqrt(t)
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d)%t,(a*d+b*c)%t
def power(x,e):
    v=(1,0)
    while e:
        if e%2:v=mul(v,x)
        x=mul(x,x)
        e//=2
    return v
for a in range(1,50):
    if gcd(a*a+1,t)>1:continue
    inv=pow(a*a+1,-1,t)
    z=((a*a-1)*inv%t,2*a*inv%t)
    if gcd(power(z,4)[1],t)==1 and power(z,4*w)==(1,0):
        print('rational parameter',a,'norm one, order divisible by w at every prime dividing t')
        break
else: raise ValueError('no order witness found')
