"""Independent depth-first exclusions and interval-union audit for the odd-power range."""
from functools import cache
from itertools import product
from math import gcd,isqrt,prod
from collections import Counter
import sys

BASE_LIMIT=3000
P=tuple(p for p in range(7,BASE_LIMIT+1,2) if all(p%d for d in range(2,isqrt(p)+1)))
N=len(P)
FULL=(1<<N)-1
NEXT=BASE_LIMIT+1
def sig(p,a):return (p**(a+1)-1)//(p-1)
def isprime(q):return q>=2 and all(q%d for d in range(2,isqrt(q)+1))
@cache
def compatible(p,a):
    s=sig(p,a)
    return sum(1<<i for i,q in enumerate(P) if q>p and (q+1)%p and s%q)
def merge(intervals):
    out=[]
    for a,b in sorted(intervals):
        if out and a<=out[-1][1]+1:
            out[-1]=(out[-1][0], max(out[-1][1],b))
        else:out.append((a,b))
    return out

@cache
def base_prefix(factors):
    ds=sorted(prod(v) for v in product(*(tuple(p**i for i in range(a+1)) for p,a in factors)))[:-1]
    intervals=[(0,0)];total=gap=0
    for i,d in enumerate(ds):
        intervals=merge(intervals+[(a+d,b+d) for a,b in intervals])
        gap=max(gap,d-total);total+=d
        if total<800:continue
        central=next(((a,b) for a,b in intervals if 2*a<=total<=2*b),None)
        if central is None:continue
        L=max(central[0],total-central[1])
        if total-2*L+1 >= 4*d:break
    else:raise ValueError('no seed interval')
    for d in ds[i+1:]:
        if d>total-2*L+1:break
        gap=max(gap,d-total);total+=d
    return total,L,gap

@cache
def profile(factors):
    basis=tuple(f for j,f in enumerate(factors) if j<8 or f[1]>1)
    b,L,g=base_prefix(basis);V=b;scale=1
    for f in factors:
        if f in basis:continue
        p,a=f
        scale*=p**a
        assert scale*g<=V-2*L+1
        V+=scale*b
    return V,scale,b,L,g
def small(factors,e):
    ds=[1]
    for p,a in factors:
        base=ds.copy()
        for j in range(1,a+1):
            if p**j>e:break
            ds.extend(d*p**j for d in base if d*p**j<=e)
    hits={0}
    for d in ds:hits.update([x+d for x in hits if x+d<=e])
    return e in hits

def check(digits):
    limit=10**digits
    st=Counter();stack=[(FULL,1,1,1,())]
    while stack:
        allowed,rad,n,s,factors=stack.pop()
        st['states']+=1
        if s>2*n:
            V,_,_,L,_=profile(factors)
            e=s-2*n
            assert L<=e<=V-L or (e<L and small(factors,e))
            st['abundant']+=1;continue
        D=2*n-s
        assert D>0
        p=P[(allowed&-allowed).bit_length()-1] if allowed else NEXT
        if n*p*p>limit:
            largest=min(limit//n,(s-1)//D)
            if largest<p:continue
            V,scale,b,L,g=profile(factors)
            assert g*scale*largest<=V-2*L+1
            assert s-D*p<=V+scale*p*b-L
            st['terminal']+=1
            for e in range(1,min(L,s-D*p+1)):
                q,r=divmod(s-e,D)
                if r or q<p or q>largest or not isprime(q) or s%q==0 or gcd(rad,q+1)>1:continue
                assert small(factors+((q,1),),e),(n,q,e)
                st['small']+=1
            continue
        m,u,v=n,s,n;available=allowed
        while True:
            q=P[(available&-available).bit_length()-1] if available else NEXT
            available&=available-1
            m*=q
            if m>limit:break
            u*=q;v*=q-1
            if u>2*v:
                if not allowed:raise ValueError('enlarge the sieve',n)
                i=(allowed&-allowed).bit_length()-1
                rest=allowed^(1<<i)
                stack.append((rest,rad,n,s,factors))
                power,ss,a=p,p+1,1
                while n*power<=limit:
                    if gcd(ss,rad)==1:
                        stack.append((rest&compatible(p,a),rad*p,n*power,s*ss,factors+((p,a),)))
                    a+=2;power*=p*p;ss=ss*p*p+p+1
                break
    print('digits',digits,'total',dict(st),'bases',base_prefix.cache_info().currsize,flush=True)
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert not small(((2,1),(5,1),(7,1)),4)
    assert small(((2,2),(3,1)),4)
    check(int(sys.argv[1]) if len(sys.argv)>1 else 100)
