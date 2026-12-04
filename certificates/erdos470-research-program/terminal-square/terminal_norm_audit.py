"""Check the terminal-square identities, local restrictions, and prime countercontrol."""
from math import gcd,isqrt
from itertools import combinations
from sympy import divisors, factorint

def verify_shape(p,y,E):
    assert 2*y*y == p*p-(E-1)*p+1
    f=p*p-E*p+E
    assert gcd(f,y)==1
    assert 4*y**4+2*(E-2)*y*y+1==f*(2*y*y+p)
    inv=pow(y,-1,f)
    assert ((2*y-inv)**2+2*E)%f==0
    assert ((2*y+inv)**2+2*(E-4))%f==0

def subset(value,ds):
    ways={0:()}
    for d in ds:
        for s,used in list(ways.items()):
            if s+d<=value and s+d not in ways:ways[s+d]=used+(d,)
    return ways[value]

def midpoint():
    B=5733;h=693693;p=181;n=h*p*p
    atoms=list(map(int,divisors(B)))
    u,v=subset(3990,atoms),subset(8400,atoms)
    omit=[r*x for r,chosen in ((1,u),(11,u),(121,v)) for x in atoms if x not in chosen]+[p*1911,p*147]
    ds=list(map(int,divisors(n)))
    assert len(set(omit))==len(omit) and set(omit)<=set(ds[:-1])
    assert sum(omit)==sum(ds)-2*n==687960
    assert all(sum(divisors(n//q))<2*(n//q) for q in factorint(n))
    print('primitive midpoint control',n,len(omit),sum(omit))

for p in range(3,401,2):
    for y in range(1,p,2):
        t=p*p+p+1-2*y*y
        if t%p:continue
        E=t//p
        if 1<E<=p and 2*y*y==p*p-(E-1)*p+1:
            assert E%16==1
            verify_shape(p,y,E)
verify_shape(23,9,17)
assert 3**2==9 and sum(divisors(81))==121 and 121!=155
print('E=17 failed-valuation control',23,9,121,155)
assert all((x*x-63)%p for p in (5,11,13,17) for x in range(p))
assert pow(6,6,13)==12 and pow(7,5,11)==10 and pow(2,5,11)==10
midpoint()
