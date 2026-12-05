from fractions import Fraction as F
from math import gcd,isqrt
from random import Random

def divs(n):
    low=[x for x in range(1,isqrt(n)+1) if n%x==0]
    return low+[n//x for x in low[::-1] if x*x!=n]

def powers(C,ps):
    for p in ps:
        v=C
        while v%p==0:v//=p
        yield p,v

def prime(p):
    return p>1 and all(p%x for x in range(2,isqrt(p)+1))

def bits(coins):
    z=1
    for q in coins:z|=z<<q
    return z

def represented(u,Z):return u>=0 and bool(Z>>u&1)

for d,A,F0,h,ps in [(585,36,36,39,[3,5,13]),(1155,3,3,3,[3,5,7,11]),(43785,92,92,105,[3,5,7,139])]:
    ds=divs(d);S=sum(ds);s=S-d
    assert d%h==0 and S==2*d-2*h and S%4==0 and F0<=h
    t=max(F(b,a) for a,b in zip(ds,ds[1:]))
    cap=F(2*h+2*A-2,d)
    assert t==3 and t*cap<1 and 2*h+2*A-2<d
    out=[]
    for p,part in powers(d,ps):
        assert prime(p)
        u=min(u for u in divs(part) if u>p)
        assert gcd(u,p)==1 and F(p,u)>cap
        out.append((p,u))
    Y=bits(ds[:-1]); Z=bits(ds)
    assert all(represented(x,Y) for x in range(F0,s-F0+1))
    holes=[]
    for E in range(2*h,S+1,4*h):
        if not represented(E,Z):
            L=d//h
            assert L%4==3 and E==d-h and (L-1)//2>1
            holes.append((E,(L-1)//2))
    print(d,'D',2*h,'anchor',A,'old prime repeat exclusions',out,'m>=',h+1,'E>=',2*d,'seam',holes)

rng=Random(470)
tested=0
for j in range(700):
    N=rng.randrange(3,60000)|1
    full=divs(N)
    for d in full[1:-1]:
        exchanges=[d*w//u for u in divs(d) for w in divs(N//d) if 1<w<u and gcd(u,w)==1]
        others=[x for x in full if x<d and d%x]
        assert sorted(exchanges)==others
        tested+=1
print('exact exchange set controls',tested)
