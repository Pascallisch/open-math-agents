"""Terminal intervals and exact odd-power prefixes for the coprime-to-30 class."""
from collections import Counter
from itertools import repeat, chain
from math import gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from packed import seed

RMIN = 5257441112503691537227178684432787022694625633171471104947914802717409742904687
def sieve(n):
    tab=bytearray(b'\1')*(n+1)
    for p in range(2,isqrt(n)+1):
        if tab[p]:tab[p*p::p]=bytes((n-p*p)//p+1)
    return tuple(i for i in range(7,n+1) if tab[i])
def prime(n):
    return n>1 and all(n%p for p in range(2,isqrt(n)+1))

def current_profile(powers):
    fixed={p for p,_ in powers[:8]}|{p for p,power in powers if power>p}
    base=tuple((p,z) for p,z in powers if p in fixed)
    _,v,L,g=seed(base)
    V,scale=v,1
    for p,z in powers:
        if p in fixed:continue
        scale*=z
        assert scale*g<=V-2*L+1,(p,L,g)
        V+=scale*v
    return V,scale,v,L,g


def small_sum(powers,E):
    ds=[1]
    for p,z in powers:
        before=ds.copy();v=p
        while v<=z and v<=E:
            ds.extend(d*v for d in before if d*v<=E)
            v*=p
    bits=1;mask=(1<<(E+1))-1
    for d in ds:
        bits|=(bits<<d)&mask
    return (bits>>E)&1


def check(digits,bound=3000):
    limit=10**digits
    P=sieve(bound);stats=Counter()
    def visit(ix,rad,n,s,powers):
        stats['nodes']+=1
        if s>2*n:
            E=s-2*n
            V,_,_,L,_=current_profile(powers)
            assert (L<=E<=V-L) or (E<L and small_sum(powers,E)),(n,E,powers)
            stats['abundant endpoints']+=1
            return
        D=2*n-s
        assert D>0
        last=powers[-1][0] if powers else 5
        split=isqrt(limit//n)
        lo=max(last+1,split+1)
        hi=min(limit//n,(s-1)//D)
        if lo<=hi:
            assert len(powers)>=8
            V,scale,v,L,g=current_profile(powers)
            assert scale*hi*g <= V-2*L+1,(n,'gap',hi,V//(scale*g))
            assert s-D*lo<=V+scale*lo*v-L
            stats['terminal intervals']+=1
            for E in range(1,min(L,s-D*lo+1)):
                q,r=divmod(s-E,D)
                if not r and lo<=q<=hi and gcd(s,q)==1 and gcd(q+1,rad)==1 and prime(q):
                    assert small_sum(powers+((q,q),),E),(n,q,E)
                    stats['small terminal excesses']+=1
        def allowed_by_repeats(p):
            cost=n;u=s;b=n
            while cost*p<=limit:
                cost*=p;u*=p;b*=p-1
                if u>2*b:return True
            return False
        assert split<=bound or not allowed_by_repeats(bound+1),(n,split,last)
        if last+1>split or not allowed_by_repeats(last+1):return
        allowed=[(i,p) for i,p in enumerate(P[ix:],ix) if s%p and gcd(p+1,rad)==1]
        for j,(i,p) in enumerate(allowed):
            if p>split:return
            cost,up,down=n,s,n
            for q in chain((q for _,q in allowed[j:]), repeat(bound+1)):
                cost*=q
                if cost>limit:return
                up*=q;down*=q-1
                if up>2*down:break
            z,sz,extra=p,p+1,1
            extra_cap=limit*rad//(n*RMIN)
            while n*z<=limit and extra<=extra_cap:
                if gcd(rad,sz)==1:
                    visit(i+1,rad*p,n*z,s*sz,powers+((p,z),))
                stats['prime powers']+=1
                z*=p*p;sz=sz*p*p+p+1;extra*=p*p
    visit(0,1,1,1,())
    print(digits,bound,dict(stats),flush=True)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert not small_sum(((2,2),(5,5),(7,7)),4)  # the weird number 70
    assert small_sum(((2,4),(3,3)),4)  # the semiperfect number 12
    check(int(sys.argv[1]) if len(sys.argv)>1 else 100)
