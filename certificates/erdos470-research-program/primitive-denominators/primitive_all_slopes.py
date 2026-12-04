"""Primitive inverse at every reduced excess numerator over bounded denominators."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import gcd,prod
from pathlib import Path
from sympy import divisors
from direct_linear_verify import recover
import gzip,json,sys

@lru_cache(None)
def factors(n):
    out=[]
    p=2
    while p*p<=n:
        a=0
        while n%p==0:n//=p;a+=1
        if a:out.append((p,a))
        p=3 if p==2 else p+2
    if n>1:out.append((n,1))
    return tuple(out)


def sum_power(p,a):
    return (p**(a+1)-1)//(p-1)


def run(high,jfixed,outname):
    c=Counter();seen={};digest=sha256()
    leaves=gzip.open(outname+'-leaves.jsonl.gz','wt',compresslevel=5)
    def reason(b,j,fs,w,task):
        c[task]+=1
        rep=json.dumps([b,j,fs,w.numerator,w.denominator,task],separators=(',',':'))+'\n'
        leaves.write(rep);digest.update(rep.encode())
    def rec(b,j,allowed,fs,N,w,possible):
        c['nodes']+=1
        v=w.denominator
        if w<=1:
            if w<1:reason(b,j,fs,w,'below');return
            reason(b,j,fs,w,'exact')
            assert N%b==0 and N==prod(p**a for p,a in fs)
            S=prod(sum_power(p,a) for p,a in fs)
            assert S*b==(2*b+j)*N
            assert all(j*(sum_power(p,a)-1)<2*b for p,a in fs)
            h=N//b;certificate=None
            # If d|h, scale a representation of j*d from d*b by h/d.
            for d in divisors(h):
                coins=[u for u in divisors(b*d) if u<b*d]
                omit=recover(coins,j*d)
                if omit is not None:
                    omit=list(map(int,omit));assert len(set(omit))==len(omit) and sum(omit)==j*d
                    assert all(b*d%u==0 and u<b*d for u in omit)
                    certificate=[int(d),omit];break
            if certificate is None:print('CANDIDATE',N,S,fs,flush=True,file=sys.stderr)
            assert N not in seen
            seen[N]=[b,j,N,S,fs,certificate]
            return
        assert v>1 and (not fs or w<2)
        if v%2==0 or gcd(v,N)>1:reason(b,j,fs,w,'parity-or-old');return
        # Use the smallest forced prime here, in contrast to the single-slope generator.
        p=min(x for x in possible if v%x==0)
        u=v;e=0
        while u%p==0:u//=p;e+=1
        e+=j%2 and e%2
        stride=2 if j%2 else 1
        if sum_power(p,e)>allowed:reason(b,j,fs,w,'forced-power');return
        while sum_power(p,e)<=allowed:
            F=sum_power(p,e)
            sub=w*Fraction(p**e,F)
            if sub<1:
                reason(b,j,fs+[(p,e)],sub,'entire-tail-below');break
            rec(b,j,allowed,fs+[(p,e)],N*p**e,sub,possible|{r for r,_ in factors(F)})
            if sub==1:break
            e+=stride
    for b in range(3,high+1,2):
        fac=factors(b);maximum=max(sum_power(p,a) for p,a in fac)
        cap=(2*b-1)//(maximum-1)
        js=range(1,cap+1) if jfixed==0 else [jfixed]
        for j in js:
            if j>cap or gcd(b,j)>1:continue
            A=(2*b-1)//j+1
            c['slopes']+=1
            rec(b,j,A,[],1,Fraction(2*b+j,b),{p for p,_ in fac})
    leaves.close()
    return dict(max_b=high,j=jfixed,stats=c,leaf_hash=digest.hexdigest(),solutions=list(seen.values()))

if __name__=='__main__':
    high,j=map(int,sys.argv[1:3]);print(json.dumps(run(high,j,sys.argv[3]),separators=(',',':')))
