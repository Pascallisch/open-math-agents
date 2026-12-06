"""Independent traversal of Duet's finite CRT partner windows."""
from collections import Counter
from sympy import primerange, factorint, isprime

def rep(p,m):
    return sum(p**i for i in range(m))

def count(m,h,t):
    blocks=0
    tested=0
    hits=[]
    for p in primerange(3,h):
        d=factorint(rep(p,m))
        if len(d)!=2:continue
        x,y=sorted(d)
        if x<=313 or x%(2*m)!=1 or y%(2*m)!=1:continue
        assert pow(p,m,x)==pow(p,m,y)==1 and p%x!=1 and p%y!=1
        blocks+=1
        # Direct modular inverse, independently of sympy's CRT routine.
        inv=pow(x,-1,y)
        for a in range(1,m):
            r=pow(p,a,x)
            for b in range(1,m):
                s=pow(p,b,y)
                v=r+x*((s-r)*inv%y)
                assert 0<=v<x*y
                while v<t*x*y:
                    if v!=p and v>2 and isprime(v):
                        tested+=1
                        z=rep(v,m)
                        assert z%x==z%y==0
                        while z%x==0:z//=x
                        while z%y==0:z//=y
                        if z==1:hits.append((p,v,x,y))
                    v+=x*y
    return blocks,tested,hits

for m,limit,periods,want in ((3,10**6,200,(5696,152259)),(5,20000,50,(270,5603)),(7,3000,20,(93,1483))):
    got=count(m,limit,periods)
    assert got==(*want,[])
    print(m,*got,flush=True)
