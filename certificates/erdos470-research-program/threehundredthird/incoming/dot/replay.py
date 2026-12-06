"""Independent finite replay of the reviewer’s unit-box grids."""
from itertools import product
from math import prod

menus=({2,4},{2,3},{3,6},{2,8})
cases=tuples=fixed_cases=0
for p in (3,5,7,11,13,17):
    u=range(1,p)
    square={x*x%p for x in u}
    sgn={x:(1 if x in square else -1) for x in u}
    orders={}
    for x in u:
        orders[x]=next(d for d in range(1,p) if pow(x,d,p)==1)
    for k in (2,3,4):
        hitset=[{x for x in u if orders[x] in menus[i]} for i in range(k)]
        cards=[len(t) for t in hitset]
        expected=(p-1)**k-prod(p-1-v for v in cards)
        for mask in range(2**k):
            inds=[i for i in range(k) if (mask>>i)&1]
            sign_hits={-1:0,1:0}
            for xs in product(u,repeat=k):
                if any(x in hitset[i] for i,x in enumerate(xs)):
                    ch=prod(sgn[xs[i]] for i in inds)
                    sign_hits[ch]+=1
                tuples+=1
            assert sum(sign_hits.values())==expected
            vary=sum(sign_hits[s]*sum(sgn[(-2*e)%p]!=s for e in u) for s in (-1,1))
            assert 2*vary==(p-1)*expected
            if len(inds)>=2:
                fulls=-prod(sum(sgn[x] for x in u if x not in hitset[i]) if i in inds
                            else p-1-cards[i] for i in range(k))
                assert sign_hits[1]-sign_hits[-1]==fulls
                fixed_cases+=2
            cases+=1
assert (cases,tuples,fixed_cases)==(168,1624560,192)
print(f'{cases} parity configurations, {tuples} literal unit tuples, {fixed_cases} fixed signs')
