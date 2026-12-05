"""Odd exact excess two with five prescribed primes and one larger fresh base."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd,prod
from pathlib import Path
from sympy import primerange,isprime,nextprime
import argparse,json

@lru_cache(32768)
def block(p,e):
    v=p**e
    return v,(p*v-1)//(p-1)

def ratio(primes):
    return Fraction(prod(primes),prod(p-1 for p in primes))

def profiles():
    small=[3,7,11,13,17,19,23,29,31]
    large=list(primerange(32,80))
    sets=[s for k in range(4) for s in combinations(small,k) if ratio((*s,*large[:6-k]))>2]
    assert sets==[(3,7,11),(3,7,13),(3,7,17)]
    for s in sets:
        q=37
        while ratio(s)*Fraction(q,q-1)**3>2:
            r=int(nextprime(q))
            while ratio(s+(q,))*Fraction(r,r-1)**2>2:
                yield s+(q,r)
                r=int(nextprime(r))
            q=int(nextprime(q))

def search(S,target=2,exterior=1,floor=None):
    stats=Counter();hits=set()
    @lru_cache(16000)
    def first(p,e,mod):
        while gcd(block(p,e)[1],mod)!=1:e+=1
        return e
    def go(n,s,known,pending,remaining,mod,last):
        # mod is the product of known prime bases coprime to the target.
        stats['nodes']+=1
        if not pending and not remaining:
            if s-2*n==target:hits.add(tuple(sorted(known)))
            return
        if len(pending)==1 and not remaining:
            p,e=pending[0]
            t=s*p-2*n*(p-1)
            top=s+target*(p-1)
            if t>0 and top%t==0:
                x=top//t;v=0
                while x%p==0:x//=p;v+=1
                if x==1 and v>=e:hits.add(tuple(sorted(known+((p,v),))))
            return
        pending=tuple((p,first(p,e,mod)) for p,e in pending)
        x,y=n,s
        for p,e in pending:
            v,z=block(p,e);x*=v;y*=z
        if y>=2*x+target:
            if y==2*x+target and not remaining:hits.add(tuple(sorted(known+pending)))
            return
        if target==2 and y in (2*x,2*x+1):return
        if y>2*x and remaining:
            # Positive shifts used for controls can already have an abundant
            # minimum prefix. Every new base multiplies that excess at least once.
            for q in primerange(last+1,target//(y-2*x)+1):
                q=int(q)
                if s%q or target%q==0:
                    go(n,s,known,pending+((q,1),),remaining-1,mod*q if target%q else mod,q)
            return
        v=2*n*prod(p-1 for p,e in pending)
        u=s*prod(p for p,e in pending)
        assert v!=u
        if v>u:
            if not remaining:return
            lo=max(last+1,(2*x-target-1)//(2*x-y)) if y<2*x else last+1
            hi=(remaining*v-1)//(v-u)
            if remaining>1 and hi>lo:
                small,big=lo-1,hi+1
                while big-small>1:
                    mid=(small+big)//2
                    if u*mid**remaining>v*(mid-1)**remaining:small=mid
                    else:big=mid
                hi=small
            if hi<lo:return
            if remaining==1 and pending and hi-lo>25:
                pos=min(range(len(pending)),key=lambda i:pending[i][0]**(pending[i][1]+1))
                p,e=pending[pos];a,b=block(p,e)
                tail=pending[:pos]+pending[pos+1:]
                go(n*a,s*b,known+((p,e),),tail,1,mod,last)
                go(n,s,known,tail+((p,e+1),),1,mod,last)
                return
            if remaining==1 and not pending and target==2:
                d=2*n-s
                candidates=sorted({(s-2)//d,2*n//d})
            else:candidates=primerange(lo,hi+1)
            for q in candidates:
                q=int(q)
                if q<lo or q>hi or s%q==0 and target%q or not isprime(q):continue
                go(n,s,known,pending+((q,1),),remaining-1,mod*q if target%q else mod,q)
            return
        assert pending
        # Increase the common lower threshold on p^(e+1) until the
        # minimum of the resulting exponent box is already too abundant.
        threshold=2
        while True:
            x,y=n,s;highs=[]
            for p,e in pending:
                f=e
                while p**(f+1)<threshold:f+=1
                f=first(p,f,mod)
                a,b=block(p,f);x*=a;y*=b;highs.append(f)
            if y>2*x+target:break
            threshold*=2
        advance=[]
        for i,(p,e) in enumerate(pending):
            tail=tuple(advance)+pending[i+1:]
            while e<highs[i]:
                a,b=block(p,e)
                go(n*a,s*b,known+((p,e),),tail,remaining,mod,last)
                e=first(p,e+1,mod)
            advance.append((p,highs[i]))
    mod=prod(p for p in S if target%p)
    go(1,1,(),tuple((p,1) for p in S),exterior,mod,S[-1] if floor is None else floor)
    for h in hits:
        assert len(h)==len(S)+exterior
        assert prod(block(p,e)[1] for p,e in h)-2*prod(p**e for p,e in h)==target
    return sorted(hits),stats
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('small',type=int,nargs='+')
    o=parser.parse_args()
    S=tuple(o.small)
    hits,counts=search(S,exterior=6-len(S),floor=31)
    print(json.dumps([S,hits,dict(counts)]),flush=True)
