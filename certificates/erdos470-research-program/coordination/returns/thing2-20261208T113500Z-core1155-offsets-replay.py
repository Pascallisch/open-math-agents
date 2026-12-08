# Signed: Thing 2. Python standard library only.
# Polynomial coefficients are ascending in t=P-1155.
from itertools import product
from collections import Counter
def add(a,b):
    c=[0]*max(len(a),len(b))
    for v in (a,b):
        for i,x in enumerate(v): c[i]+=x
    return tuple(c)
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return tuple(c)
def times(k,a): return tuple(k*x for x in a)
def prod(a):
    b=(1,)
    for x in a:b=mul(b,x)
    return b
P=(1155,1)
def factors(c,h):
    p=(1155+c,1)
    if h==1:return add(p,(1,)),p
    if h==0:return p,add(p,(-1,))
    z=mul(p,p)
    return add(add(z,p),(1,)),z
def num(offsets,heights):
    u,v=zip(*(factors(c,h) for c,h in zip(offsets,heights)))
    return add(mul((2304,2),prod(u)),times(-2,mul(P,prod(v))))
def positive(a):
    return a[0]>0 and min(a)>=0
cases=Counter(); exceptions=[]
for d in (2,4,8):
    for y in range(-d+2,d//2+1,2):
        for z in range(y+2,2*d+1,2):
            if any(y%p==0 or z%p==0 for p in (3,5,7,11)):continue
            cases['supports']+=1
            offsets=(-d,y,z)
            for h in product((1,2),repeat=3):
                hi=num(offsets,tuple(1 if v==1 else 0 for v in h))
                lo=num(offsets,h)
                if positive(times(-1,hi)):
                    cases['always deficient']+=1
                elif positive(add(times(50,lo),times(-1,mul(P,P)))):
                    cases['large actual excess']+=1
                else:
                    exceptions.append((offsets,h))
                    assert lo[:2]==(140*1155-210,140) and not any(lo[2:])
assert cases=={'supports':19,'always deficient':104,'large actual excess':47},cases
assert exceptions==[((-8,-2,4),(1,1,1))]
print(dict(cases), 'exception:',exceptions,'E=140(P-8)+910')
