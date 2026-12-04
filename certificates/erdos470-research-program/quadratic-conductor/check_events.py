"""Exact arithmetic controls for a partial index before and after a saturation event."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import prod

seen=Counter()
for s in range(1,5):
    M=2**(s+3)*(s+1)
    eps=F(1,M**(4**s))
    for ps in combinations((3,5,7,11,13,257,65537),s):
        for es in product((1,2,5,12),repeat=s):
            h=prod(p**e for p,e in zip(ps,es))
            end=prod(F(p**(e+1)-1,(p-1)*p**e) for p,e in zip(ps,es))
            if end>=2:continue
            events=sorted((t,scale) for p,e in zip(ps,es) for t,scale in
                          ((p,F(p,p-1)),(p**(e+1),1-F(1,p**(e+1)))))
            state=F(1)
            denom=1
            cut=False
            for t,scale in events:
                assert state!=2 and state.denominator<=denom
                if t>=M*denom and not cut:
                    assert abs(end-state)<=F(1,2*denom)
                    assert abs(2-end)>=F(1,2*denom)
                    cut=True
                assert abs(state*scale-state)<=F(3,2)**(s+1)/t
                state*=scale
                denom*=t
            assert end==state and 2-end>=eps
            if not cut:assert h<=denom<=M**(4**s-1)
            seen['early cut' if cut else 'no cut']+=1
print(dict(sorted(seen.items())))
