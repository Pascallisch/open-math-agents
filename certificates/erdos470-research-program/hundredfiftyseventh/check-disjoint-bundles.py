from math import gcd,isqrt
def divs(m):
    return sorted({x for d in range(1,isqrt(m)+1) if m%d==0 for x in (d,m//d)})
def sigma(m):return sum(divs(m))
def prime(m):return m>=2 and len(divs(m))==2
def sums(xs):
    out={0}
    for x in xs:out|={z+x for z in out}
    return out
controls=[
 (5985,510,285,15,315,[(9,21)],[15,45,105]),
 (600495,2850,1995,95,1995,[(43,147)],[665]),
 (43065,270,165,3,165,[(1,5),(11,55)],[33]),
 (15015,2226,1155,7,1155,[(39,143),(91,273)],[7,21,35,77,385]),
]
for n,e,d,g,a,bs,xs in controls:
    assert e==sigma(n)-2*n and e%2==0 and e>0 and d<=e<2*d and n%d==0
    assert all(2*(n//p)>sigma(n//p) for p in divs(n) if prime(p))
    assert gcd(d,e)%g==0 and a%g==0
    rep=[a]+[z for b in bs for z in b]+xs
    assert len(set(rep))==len(rep) and sum(rep)==e and all(0<z<n and n%z==0 for z in rep)
    base=sums(divs(d//g)[:-1])
    missing=e not in sums(x for x in divs(n)[:-1] if x%g==0 and x<=e)
    if n in (5985,600495):assert missing and gcd(n//d,d)>1
    if n==43065:
        assert all((e-a-sum(p))//g not in base for p in bs)
        assert all(gcd(x,5)==1 and n%(5*x)==0 and 5*x<d for x in [1,11])
    if n==15015:
        assert set(range(45,76,2))<=base and (e-d)//g==153 not in base
        assert 13<=16 and 26<=16+13
    observed_gap=max(y-x for x,y in zip(sorted(sums(divs(d))),sorted(sums(divs(d)))[1:]))
    ds=divs(d)
    assert observed_gap==max(x-sum(ds[:i]) for i,x in enumerate(ds))
    print(n,'excess',e,'all-multiples misses:',missing,'certificate:',rep)
