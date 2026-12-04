from fractions import Fraction as F
from functools import lru_cache
from itertools import product
P=(3,7,19,23,29)
def idx(p,e): return F(p,p-1) if e==0 else F((p**(e+1)-1)//(p-1),p**e)
def core(es):
    z=F(1)
    for p,e in zip(P,es): z*=idx(p,e)
    return z
@lru_cache(None)
def cover(es):
    h=core(es)
    free=[i for i,e in enumerate(es) if not e]
    if h<2: return h
    if not free: return F(0)
    assert h>2
    t=1
    while core(tuple(e or t for e in es))<2: t+=1
    return max((cover(es[:i]+(k,)+es[i+1:]) for i in free for k in range(1,t)),default=F(0))
top=cover((0,)*5)
assert top==F(24149924309720,12074975418681)
p=1820739
assert top*F(p,p-1)**2<2
holes=[2,5,6,14,15,18]
for lo,hi,mins,expected in [(155057,384734,(8,4,3,2,2),(3**8*7**4,(3**9-1)//2*((7**5-1)//6)-3**8*7**4)),
                            (709,1007,(5,3,1,1,1),(83349,62251)),
                            (1009,5922,(5,3,2,1,1),(83349,62251)),
                            (5923,27204,(7,4,2,2,2),(5250987,3936293))]:
    for i,k in enumerate(mins):
        if k==1: continue
        e=[0]*5
        e[i]=k-1
        assert core(e)*F(lo,lo-1)*F(lo+2,lo+1)<2
    a,b=mins[:2]
    H=3**a*7**b
    S=0; gap=0; bits=1
    for d in sorted(3**i*7**j for i in range(a+1) for j in range(b+1) if (i,j)!=(a,b)):
        gap=max(gap,d-S)
        S+=d
        bits|=bits<<d
    low_missing=~bits&((1<<(S//2+1))-1)
    assert (H,S)==expected and gap==3 and low_missing.bit_length()-1==135
    assert 100*S>=73*H and 3*hi<=S-271
    w=[1]
    for p,e in zip(P,mins):
        w=[d*p**j for d in w for j in range(e+1) if d*p**j<136]
    z=1
    for d in w: z|=z<<d
    assert [i for i in range(1,136) if not(z>>i&1)]==holes
    print(lo,hi,mins,H,S,gap,holes)
print("maximum first-five index:",top,"boxes",cover.cache_info().currsize)
