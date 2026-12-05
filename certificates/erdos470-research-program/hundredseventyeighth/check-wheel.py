"""Independent residue vector scan and exact rational margins."""
from itertools import product,islice
from math import gcd
from fractions import Fraction as Q

H=906465
for A,target,expectedB in ((208,8326,466),(336,-5180,335)):
    t=tuple((x,x%11,x%13,x%17,x%19) for x in range(-A,1501,2) if gcd(x,H)==1)
    least=None;B=0;n=0
    for b,c,d,e in product(range(11),range(13),range(17),range(19)):
        x=list(islice((v for v,r,s,u,w in t if r!=b and s!=c and u!=d and w!=e),105))
        assert len(x)==105
        ss=sum(x)
        least=ss if least is None else min(least,ss)
        B=max(B,1-x[0],x[-1])
        n+=1
    assert n==46189 and (least,B)==(target,expectedB)
    gap=5460+least-Q(105*B*B,H-B)
    assert gap>(13760 if A==208 else 0)
    print(A,n,least,B,'exact margin',gap)
assert 338>=2*129 and 338>=210
assert 3*(H-210-2*129+2)>=2*H-210+2*129
print('fixed-anchor F <= 129 admission bounds verified')
for m in range(35,1000):
    r=m%8
    T=[-2*m+2+30*(i//8) for i in range(m)]
    assert Q(m*(m-1),2)+sum(T)==Q(3*m*(m-36)+15*r*(8-r),8)
    assert max(1-T[0],T[-1])<=2*m
    assert Q(4*m**3,16*m*m-2*m)<Q(3*m,8)<=Q(3*m*(m-36)+15*r*(8-r),8)
print('general 30-wheel identity and exact remainder (965 finite controls)')
