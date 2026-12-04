from fractions import Fraction as F
from itertools import combinations,product
from math import prod
from explore import gaps,h,primes
from functools import lru_cache
h=lru_cache(None)(h)
def candidates(base):
    work=[((1,)*len(base), (True,)*len(base))]
    results=set()
    while work:
        aa,free=work.pop()
        low=[h(p,a) for p,a in zip(base,aa)]
        if prod(low)>=2:
            results.add(aa)
            continue
        hi=[h(p,None) if f else l for p,l,f in zip(base,low,free)]
        if prod(hi)<=2: continue
        k=max(range(len(base)),key=lambda j: hi[j]/low[j])
        assert free[k]
        work.append((aa,free[:k]+(False,)+free[k+1:]))
        work.append((aa[:k]+(aa[k]+1,)+aa[k+1:],free))
    return [aa for aa in sorted(results) if all(prod(h(p,a-(i==j)) for j,(p,a) in enumerate(zip(base,aa)))<2 for i in range(len(base)))]
def supports():
    yield from ((3,5,p) for p in [7,11,13])
    for p in (5,7):
        for q in primes(31):
            if q<=p or h(3,None)*h(p,None)*h(q,None)**2<=2: continue
            base=(3,p,q)
            for cap in (4,8):
                hits,m,bound=gaps(base,cap)
                if not hits: break
            assert not hits
            for r in primes(int(bound)):
                if r>q:
                    yield (*base,r)
def entry(base,aa):
    n=prod(p**a for p,a in zip(base,aa))
    excess=prod((p**(a+1)-1)//(p-1) for p,a in zip(base,aa))-2*n
    return n,excess
if __name__=='__main__':
    rows=[]
    for base in supports():
        for aa in candidates(base):
            n,excess=entry(base,aa)
            rows.append((n,excess,base,aa))
    print('total',len(rows),'by k',{k:sum(len(base)==k for n,e,base,aa in rows) for k in (3,4)})
    print('highest n',max(rows))
    print('highest E',max(rows,key=lambda row:row[1]))
    print('3-support',[(n,base,aa) for n,e,base,aa in rows if len(base)==3])
    print('huge E',[(n,e,base,aa) for n,e,base,aa in rows if e>10000000][:10])
