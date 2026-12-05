"""Support-only search. Optimize repeat locations after choosing a support."""
from math import prod,gcd,isqrt
import json

def bound(support,required,t):
    optional=[p for p in support if p not in required]
    sats=required.union(optional[:t-len(required)])
    return prod(p if p in sats else p+1 for p in support)>2*prod(p-1 if p in sats else p for p in support)

def covers(k,t,odd_only,floor):
    def visit(xs,required,P):
        if bound(xs,required,t):
            return xs
        count=k-len(xs)
        if not count:return
        available=lambda p:gcd(P,p+1)==1 or (not odd_only and len(required)<t)
        start=xs[-1]+2 if xs else floor+2
        while True:
            # Rebuild the optimistic completion for this lower bound on the next prime.
            ys=[]
            p=start
            while len(ys)<count:
                if available(p) and all(p%i for i in range(3,isqrt(p)+1,2)):
                    ys.append(p)
                p+=2
            if not bound(xs+ys,required,t):
                return
            p=ys[0]
            found=visit(xs+[p],required if gcd(P,p+1)==1 else required|{p},P*p)
            if found:return found
            start=p+2
    return visit([],set(),1)

for filename,floor in [('repeat-rank.jsonl',1),('repeat-no35.jsonl',5)]:
    for line in open(filename):
        d=json.loads(line); t=d['budget']; k=d['min_rank']; mode=d['odd_only']
        if t>2:continue
        assert not covers(k-1,t,mode,floor)
        assert covers(k,t,mode,floor)
        bases,exps=d['bases'],d['exponents']
        assert len(bases)==k==len(set(bases)) and min(bases)>floor
        assert all(x%2 and all(x%i for i in range(3,isqrt(x)+1,2)) for x in bases)
        assert sum(e!=1 for e in exps)<=t and (not mode or all(e%2 for e in exps))
        n=prod(p**e for p,e in zip(bases,exps))
        s=prod(sum(p**j for j in range(e+1)) for p,e in zip(bases,exps))
        assert gcd(n,s)==1 and s>2*n
        print(floor,mode,t,k,'lower and upper verified',flush=True)
