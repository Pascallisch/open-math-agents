"""Check directly for a common root of the terminal quartic and the unit-orbit power condition."""
import json
from math import isqrt
from pathlib import Path
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_gcd, gf_pow_mod, gf_sub

here=Path(__file__).resolve().parent
data=json.loads((here/'norm-five-seed.json').read_text())
t,w,u=(data[k] for k in ('t','w','U'))
y=isqrt((u*u-5)//t)
assert u*u-t*y*y==5 and t==4*w-1
assert t%120==91 and w%16==9 and u%60==36
assert pow(2,(w-1)//2,w)==1
g=2
while pow(g,(w-1)//2,w)==1:
    g+=1
i=pow(g,(w-1)//4,w)
assert i*i%w==w-1
quartic=[3,-8,6,-40,75]
power=(w-1)//8
for sign in (-1,1):
    seed=(u+sign*i*y)%w
    assert seed
    rem=gf_sub(gf_pow_mod([1,0],power,quartic,w,ZZ),[pow(seed,power,w)],w,ZZ)
    result=gf_gcd(quartic,rem,w,ZZ)
    assert result==[1]
    print('embedding',sign,'quartic gcd',result)
# Both possible reductions of a positive norm-one generator modulo 5 have order 4.
images={(d*d+1+e*d*b)%5 for d in range(5) for b in range(5)
        for e in (1,-1) if (d*d-t*b*b+2)%5==0}
assert images=={2,3}
print('unit images modulo 5',sorted(images),'seed digits t,w,U',*[len(str(x)) for x in (t,w,u)])
