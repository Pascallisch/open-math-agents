"""Complete branch pruning by a scaled omission on factors already forced into N."""
import json
from functools import lru_cache
from math import gcd, lcm, prod
from fractions import Fraction
from pathlib import Path
import runpy

here=Path(__file__).resolve().parent
fac=runpy.run_path(str(here/'mordell_scale.py'))['factors']


def from_factors(f,limit):
    ds=[1]
    for p,e in f:
        powers=[p**i for i in range(e+1) if p**i<=limit]
        ds=[x*y for x in ds for y in powers if x*y<=limit]
    return sorted(ds)


@lru_cache(maxsize=10000)
def certificate(b,j,d):
    n,target=b*d,j*d
    ds=from_factors(fac(n),target)
    ds=[x for x in ds if x<n]
    mask=(1<<(target+1))-1
    history=[1]
    for i,x in enumerate(ds):
        history.append((history[-1] | (history[-1]<<x)) & mask)
        if history[-1]>>target:
            v=target;out=[]
            for k in range(i,-1,-1):
                if not ((history[k]>>v)&1):
                    out.append(ds[k])
                    v-=ds[k]
            assert v==0 and len(out)==len(set(out)) and sum(out)==target
            return tuple(out)
    return ()


def prune(b,j,partial):
    h=partial//b
    # Only small factors are needed to test d <= 2000.
    small=[]
    for p in primes:
        if p>h:break
        if h%p==0:
            e=0
            while h%p==0:e+=1;h//=p
            small.append((p,e))
    for d in from_factors(small,2000):
        coins=certificate(b,j,d)
        if coins:return d,coins
    return None


def census(b,j,budget):
    stack=[(1,Fraction(2*b+j,b))]
    cuts={};leaves=[];nodes=0
    while stack and nodes<budget:
        n,r=stack.pop();nodes+=1
        if r==1:
            leaves.append(n);continue
        v=r.denominator
        if r<1 or (n>1 and r>=2) or v==1 or v%2==0 or gcd(n,v)>1:continue
        mandatory=[(p,e,(p**(e+1)-1)//(p-1)) for p,e in fac(v)]
        if any(j*(s-1)>=2*b for _,_,s in mandatory):continue
        lower=Fraction(prod(s for _,_,s in mandatory),v)
        if lower>r:continue
        finding=prune(b,j,lcm(b,n*v))
        if finding:
            d,coins=finding;cuts[d]=coins;continue
        if lower==r:
            leaves.append(n*v);continue
        p,e,s=max(mandatory)
        a=p**e
        while j*(s-1)<2*b:
            w=r*Fraction(a,s)
            if w<1:break
            stack.append((n*a,w))
            if w==1:break
            a*=p;s=s*p+1
    return dict(b=b,j=j,nodes=nodes,cuts=cuts,leaves=leaves,pending=len(stack))


from sympy import primerange
primes=tuple(primerange(2,2001))
if __name__=='__main__':
    for row in (here/'primitive1000.jsonl').read_text().splitlines():
        d=json.loads(row)
        if d['status']=='bounded':
            print(json.dumps(census(d['b'],d['j'],70000)),flush=True)
