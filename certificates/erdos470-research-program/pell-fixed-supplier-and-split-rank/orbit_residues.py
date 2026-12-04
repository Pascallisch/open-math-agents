"""Verify the whole phase obstruction from the continued fraction and public index file."""
import json
from math import gcd, isqrt
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)
here=Path(__file__).resolve().parent
data=here if (here/'quartic48-seed-nine-index.gp').exists() else here.parent/'existence'
n,D=map(int,(data/'quartic48-seed-nine-index.gp').read_text().split())
seed=21339984
t=seed**2-5
p=1751821
assert all(p%d for d in range(2,isqrt(p)+1))
eta=(714008,1723335)
def mul(a,b):
    x,y=a
    z,w=b
    return (x*z+t*y*w)%p,(x*w+y*z)%p
def power(a,n):
    value=(1,0)
    while n:
        if n&1:
            value=mul(value,a)
        a=mul(a,a)
        n//=2
    return value

order=350364
assert order==2**2*3*7*43*97
assert power(eta,order)==(1,0)
assert all(power(eta,order//q)!=(1,0) for q in (2,3,7,43,97))
assert D%order==0 and n%order==294558
point=mul((seed,1),power(eta,n%order))
assert point==(p-2,1203196)
assert (point[0]**2-t*point[1]**2-5)%p==0 and (seed+2)//2>p
bad=[]
a=(seed%p,1)
for i in range(order):
    U=a[0]
    suppliers=(U+2,U+1,3*U+5)
    for j,v in enumerate(suppliers):
        if v%p==0:bad.append((i,j))
    a=mul(a,eta)
assert a==(seed%p,1)
print('p, order, n mod order, D mod order, point:',p,order,n%order,D%order,point)
print('full cycle of prohibited residues (0,1,2 label r,p,q):',bad)
early=json.loads((data/'quartic48-seed-1709-coset.json').read_text())
offset,base_step=early['base'],early['step']
s=2357
first=offset+base_step*((2165-offset)*pow(base_step,-1,s)%s)
step=s*base_step
cycle=order//gcd(step,order)
assert cycle==97 and gcd(cycle,early['norm_group'])==1
indices=[j for j in range(cycle) if any((first+step*j)%order==b for b,_ in bad)]
assert indices==[3]
print('preliminary family: prohibited j modulo',cycle,indices)
