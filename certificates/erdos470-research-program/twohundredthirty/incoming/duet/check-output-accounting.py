from bisect import bisect_right
from math import isqrt, prod

def primes(n):
    truth=bytearray(b'\1')*(n+1)
    truth[0:2]=b'\0\0'
    for d in range(2,isqrt(n)+1):
        if truth[d]:truth[d*d:n+1:d]=bytes((n-d*d)//d+1)
    return [i for i,b in enumerate(truth) if b]

P=primes(50000)
N=10**80
for m,L,n_ell,nvalues, n_dual in (
 (3,50000,2526,523044609,88),(5,50000,1258,129616032,1),
 (7,50000,839,57726930,0),(11,30000,319,9347694,0),
 (13,30000,264,6322255,0),(17,20000,140,1940203,0),
 (19,20000,118,1367740,0),
):
    eligible=[p for p in P if 313<p<=L and p%(2*m)==1]
    assert len(eligible)==n_ell
    pool={}
    for l in eligible:
        xs=[]
        v=l
        while v<=N//eligible[0]:
            xs.append(v)
            v*=l
        pool[l]=xs
    union=sorted(v for xs in pool.values() for v in xs)
    total=sum(bisect_right(union,N//x)-bisect_right(xs,N//x)
              for xs in pool.values() for x in xs)
    assert total==2*nvalues
    # Every two distinct prime outputs occurring once have product <= L²,
    # so the base is <= L for all lengths. Direct independent enumeration.
    E=set(eligible)
    found=[]
    for p in P:
        R=sum(p**i for i in range(m))
        if R>L*L:break
        for l in eligible:
            if l*l>=R:break
            if R%l==0 and R//l in E:
                found.append((p,l,R//l))
    assert len(found)==n_dual
    assert len({(x,y) for p,x,y in found})==n_dual
    print(m,len(eligible),total//2,len(found))
print("All product-domain counts and (1,1) solutions replayed; not an inverse search for higher output powers")
