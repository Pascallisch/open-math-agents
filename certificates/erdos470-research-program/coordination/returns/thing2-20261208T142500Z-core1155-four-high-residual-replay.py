# Signed: Thing 2. Exact integer polynomial certificate for two exceptional donor regimes.
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod as iprod

def add(a,b):
    c=[0]*max(len(a),len(b))
    for v in (a,b):
        for i,x in enumerate(v):c[i]+=x
    return tuple(c)
def times(k,a):return tuple(k*x for x in a)
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return tuple(c)
def prod(polys):
    v=(1,)
    for p in polys:v=mul(v,p)
    return v
def positive(a):return a[0]>0 and min(a)>=0
@lru_cache(None)
def factors(p,h):
    if h==1:return add(p,(1,)),p
    if h==0:return p,add(p,(-1,))
    z=mul(p,p)
    return add(add(z,p),(1,)),z

def comparison(P,ps,heights):
    u,v=zip(*(factors(p,h) for p,h in zip(ps,heights)))
    return add(mul(add(times(2,P),(-6,)),prod(u)),times(-2,mul(P,prod(v))))

def certify(P,configs,only_constant=False):
    count=Counter()
    ok=(lambda p:p[0]>0) if only_constant else positive
    for ps in configs:
        count['supports']+=1
        if ok(times(-1,comparison(P,ps,(0,)*4))):
            count['saturated negative']+=1
            continue
        for e in product((1,2),repeat=4):
            up=comparison(P,ps,tuple(1 if j==1 else 0 for j in e))
            if ok(times(-1,up)):
                count['always deficient']+=1
                continue
            lo=comparison(P,ps,e)
            cutoff=add(times(9,ps[0]),(3,))
            assert ok(add(lo,times(-1,cutoff))),(P,ps,e)
            count['above high-repair cutoff']+=1
    return dict(count)

P0=1155
P=(P0,1)
def reciprocal_bound(entries):
    # 3/P - sum(1/entry)>0, after multiplication by all positive denominators.
    out=times(3,prod(entries))
    for i in range(len(entries)):
        out=add(out,times(-1,mul(P,prod(entries[:i]+entries[i+1:]))))
    assert positive(out)
lin=lambda m,c:(m*P0+c,m)
reciprocal_bound(tuple(lin(m,c) for m,c in ((1,-8),(1,18),(2,-17),(2,-15))))
reciprocal_bound(tuple(lin(m,c) for m,c in ((1,-8),(1,-4),(2,-17),(2,70))))

def large_configs(start,small=False):
    for a in range(-8,18,2):
        for b in range(a+2,18,2):
            if gcd(a*b,1155)!=1:continue
            if small and (a not in (-4,-2,8,16) or b not in (-4,-2,8,16)):continue
            for c in range(a-9,70,2):
                if gcd(c,1155)!=1:continue
                for d in range(c+2,70,2):
                    if gcd(d,1155)!=1:continue
                    yield tuple((start*m+u,m) for m,u in zip((1,1,2,2),(a,b,c,d)))

base=certify((1155,1),large_configs(1155,True),True)
large=certify((449295,1),large_configs(449295))
assert large=={'supports':2798,'above high-repair cutoff':1431,'always deficient':297,'saturated negative':2690}
print('both distant, base:',base,'; other prefixes:',large)

def close_configs():
    for a in range(-13,0,2):
        for b,c,d in combinations(range(a+2,a+11,2),3):
            offsets=(a,b,c,d)
            if gcd(iprod(offsets),385)==1:
                yield tuple((1540+u,4) for u in offsets)
# If all four bases <=4h-4, justify the analytic bound in the paper by a positive polynomial.
h=(385,1); P=(1155,3); kminus4=(1536,4)
f=add(mul(add(times(2,P),(-6,)),prod((add(kminus4,(1,)),)*4)),
      times(-2,mul(P,prod((kminus4,)*4))))
assert positive(add(mul(P,f),times(-1,prod((kminus4,)*4))))
close=certify((1155,3),close_configs())
assert close=={'supports':3,'above high-repair cutoff':16,'saturated negative':2}
print('all clustered:',close)
