"""Exact finite cell and lifting controls for the normalized terminal equation."""
from itertools import product
from math import prod
from random import Random

def v(n,p):
    r=0
    while n%p==0:
        r+=1
        n//=p
    return r

def calculate(xs,es,t,s,a):
    return t*prod(x**e for x,e in zip(xs,es))-s*prod(sum(x**k for k in range(e+1)) for x,e in zip(xs,es))-a

def partial(xs,es,t,s,i):
    R=prod(x**e for x,e in zip(xs,es))
    W=prod(sum(x**k for k in range(e+1)) for j,(x,e) in enumerate(zip(xs,es)) if j!=i)
    return t*R*es[i]//xs[i]-s*W*sum(k*xs[i]**(k-1) for k in range(1,es[i]+1))

def test(p,es,t,s,a,expected):
    u=2 if p==2 else 1
    d=min(min(v(e,p) for e in es),v(s,p))
    width=p**u;scale=p**(d+u)
    roots=[]
    for xs in product([x for x in range(1,width) if x%p],repeat=len(es)):
        F=calculate(xs,es,t,s,a)
        if F%scale:
            continue
        for i in range(len(es)):
            if partial(xs,es,t,s,i)//p**d%p==0:
                continue
            V=list(xs)
            step=width
            for k in range(1,6):
                found=[]
                for z in range(p):
                    W=V.copy();W[i]+=z*step
                    if calculate(W,es,t,s,a)%(scale*p**k)==0:
                        found.append(W)
                assert len(found)==1
                V=found[0];step*=p
            roots.append(tuple(V))
            break
    assert bool(roots)==expected,(p,es,t,s,a,roots)

# Nontrivial high regimes at odd primes and 2, the dyadic boundary,
# and ordinary-derivative-vanishing/rescaled-unit in the resonant regime.
for sample in [
 (3,(3,6),1,9,8,True), (3,(6,12),1,9,8,False),
 (5,(5,10),1,25,7,True), (5,(5,10),1,25,2,False),
 (2,(4,8),1,16,1,True), (2,(4,8),1,16,9,False),
 (2,(4,8),1,8,9,True), (2,(4,8),1,8,1,False),
 (2,(3,2),1,2,1,True), (2,(1,1),1,1,1,True),
 (2,(3,),1,1,1,True), (3,(3,),1,3,7,True),
]:
    test(*sample)
for x in (1,3,5,7,9,11,13,15):
    assert calculate((x,),(5,),3,1,5)%16==8
# Random integer slab checks, before solving any affine congruence.
rng=Random(470)
for p in (2,3,5,7,11):
    u=2 if p==2 else 1;w=p**u
    for _ in range(200):
        es=tuple(rng.randrange(1,40) for _ in range(3))
        t=1+p*rng.randrange(1,10); s=p**rng.randrange(5)*rng.randrange(1,10)
        xs=tuple(rng.choice([j for j in range(1,w) if j%p]) for _ in es)
        ys=tuple(rng.randrange(p) for _ in es)
        a=rng.randrange(-20,20)
        k=min(v(s,p),*(v(e,p) for e in es))
        delta=calculate(tuple(x+w*y for x,y in zip(xs,ys)),es,t,s,a)-calculate(xs,es,t,s,a)
        linear=w*sum(y*partial(xs,es,t,s,j) for j,y in enumerate(ys))
        assert delta%(w*p**k)==0 and (delta-linear)%(w*p**(k+1))==0
print('1,000 scaled Taylor checks; 12 local-case controls; singular mod 8 passes and mod 16 fails.')

# Cross-prime finite modulus identity with one singleton and one odd power.
from math import gcd
for m in range(2,125):
    for t,a in ((1,1),(3,5),(11,-7)):
        if gcd(t*a,m)!=1:
            continue
        for e in (1,3,5,9,13):
            for s in (1,6,15):
                x=(-a*pow(t,-1,m))%m
                assert gcd(x,m)==1 and calculate((x,m-1,1),(1,e,2),t,s,a)%m==0
# Arbitrary other frozen unit residues: at most 2j unit roots are lost.
for l in (5,7,11,13,17,19):
    for j in range(1,(l-1)//2):
        for A,a in product(range(1,l),repeat=2):
            for B in range(l):
                count=0
                for y in range(1,l):
                    S=sum(pow(y,e,l) for e in range(j+1))%l
                    C=(A*pow(y,j,l)-B*S)%l
                    D=(a+B*S)%l
                    if C and D:
                        x=D*pow(C,-1,l)%l
                        assert x and (C*x-D)%l==0
                        count+=1
                assert count>=l-1-2*j
print('Singleton/odd finite-modulus identity and large-odd-prime root-count controls passed.')

# Independent enumeration at the finite deciding precision for the dyadic singleton.
def vcap(n,b):
    if not n:return b
    return min(v(abs(n),2),b)
count=0
for heights in ((2,),(4,),(8,),(2,4),(4,6),(4,8)):
    b=min(v(e,2) for e in heights)
    power=b+1; modulus=2**power
    even_data=set()
    for ys in product(range(1,modulus,2),repeat=len(heights)):
        R=prod(pow(y,e,modulus) for y,e in zip(ys,heights))%modulus
        S=prod(sum(pow(y,i,modulus) for i in range(e+1)) for y,e in zip(ys,heights))%modulus
        even_data.add((R,S))
    for t,s,a in product(range(-7,8,2),repeat=3):
        found=any(vcap(t*R-s*S,power)==vcap(a+s*S,power) for R,S in even_data)
        m=min(b,vcap(t-s,power))
        assert found==(vcap(t+a,power)>m)
        count+=1
print(count,'dyadic singleton cells: finite unit solvability matches the exact lifting condition.')
