"""Check exact rational ratios under variable marked rank, height and spacing."""
from fractions import Fraction as F
from random import Random
from math import prod
from collections import Counter
rng=Random(470)
c=Counter()
for k in (3,4,5,8,16,24,48):
    for sample in range(25):
        ts=([2*j for j in range(k)] if sample%2==0 else
            [0,*sorted(rng.sample(range(2,10*k*k,2),k-1))])
        es=[rng.choice((1,2,3,10,50,100)) for _ in ts]
        T=ts[-1]
        q=1000*(T+1)+1
        u=[t-int(e>=2) for t,e in zip(ts,es)]
        mu=F(sum(u),k)
        y=q+mu
        V=sum((w-mu)**2 for w in u)
        D=k*V-k*es.count(2)-F(k*k*(k*k-1),12)
        assert V>=F(k**3,8) and D>=k*V/8
        c2=sum(e>=2 for e in es)-sum(ts)+k*(k-1)//2
        assert k*q-c2==k*y-k*(k-1)//2
        G=prod(F((q+t)**(e+1)-1,(q+t-1)*(q+t)**e) for t,e in zip(ts,es))-1
        J=k*k-(k*q-c2)*G
        assert F(1,2)<G*y/k<2 and F(1,2)<-J*y*y/D<2
        assert F(1,16)<(-J/G)*q/V<4
        c[k]+=1
print('Exact rational ratio and variance controls, varying rank and height:',dict(c))
