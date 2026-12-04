"""Independent stdlib search. Broad exponent cells and conservative primality."""
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys

@lru_cache(maxsize=200000)
def prime_possible(n):
    if n<2:return False
    if n>10000000:
        # Retaining a composite only broadens the negative search.
        return all(n==p or n%p and pow(p,n-1,n)==1 for p in (2,3,5,7,11,13))
    return all(n%d for d in range(2,isqrt(n)+1))

@lru_cache(maxsize=10000)
def geometric(p,e):
    P=p**e;return (P,(P*p-1)//(p-1))

def audit(a,rank,cap):
    counts=Counter();unsearched=[]
    def rec(cells,left):
        H=V=hiN=hiD=1
        for p,e,step in cells:
            z,v=geometric(p,e);H*=z;V*=v
            if step:hiN*=p;hiD*=p-1
            else:hiN*=v;hiD*=z
        fixed_sigma=prod(geometric(p,e)[1] for p,e,k in cells if not k)
        rad=prod(p for p,e,k in cells)
        if 14%gcd(rad,fixed_sigma) or fixed_sigma%49==0:return
        counts['visited']+=1
        if V>=2*H:
            if left==0 and V==2*H+14:
                rec0=dict(N=H,sigma=V,factors=[(p,e) for p,e,k in cells])
                Path(__file__).with_name('ALERT-E14-RANK-AUDIT.json').write_text(json.dumps(rec0))
                raise RuntimeError(rec0)
            return
        if left==0 and hiN<=2*hiD:return
        def split():
            # Split into three exponent values and the open remainder. Select
            # the earliest exponent whose geometric denominator has least size.
            ways=[(p**e,i) for i,(p,e,k) in enumerate(cells) if k]
            _,i=min(ways)
            p,e,step=cells[i]
            for j in range(3):
                rec(cells[:i]+((p,e+j*step,0),)+cells[i+1:],left)
            rec(cells[:i]+((p,e+3*step,step),)+cells[i+1:],left)
            counts['axis_splits']+=1
        if not left or hiN>=2*hiD:
            split();return
        # Bernoulli with the next p/(p−1) on each remaining base supplies
        # the deliberately loose bound below, without root-finding.
        last=cells[-1][0]
        lo=last+1
        if left==1:
            lo=max(lo,2*H//(2*H-V))
            hi=2*hiD//(2*hiD-hiN)
            if any(k for _,_,k in cells) and hi-lo>24:
                split();return
            counts['max_last']=max(counts['max_last'],hi)
        else:
            hi=(2*hiD*left-1)//(2*hiD-hiN)
            counts['max_earlier']=max(counts['max_earlier'],hi)
            if hi>cap:
                unsearched.append([cells,left,max(lo,cap+1),hi])
                hi=cap
        for p in range(lo+(lo%2==0),hi+1,2):
            if p in (11,13) or p==5 and a!=1 or not prime_possible(p):continue
            if p!=7 and fixed_sigma%p==0:continue
            if left>1 and hiN*p**left<=2*hiD*(p-1)**left:break
            # Include every positive even exponent and keep only the mod-3
            # classes giving a 3-free sum. On 7 the character forces 0 mod6.
            if p==7:classes=((6,6),)
            elif p%3==1:classes=((4,6),(6,6))
            else:classes=((2,2),)
            for e,step in classes:
                if left==1 and prod(geometric(x,y)[1]%3 for x,y,z in cells)*geometric(p,e)[1]%3!=2:continue
                rec(cells+((p,e,step),),left-1)
    rec(((3,a,0 if a==1 else 4),),rank-1)
    return dict(rank=rank,first_min=a,counts=counts,unsearched=unsearched)
if __name__=='__main__':
    a,k,c=map(int,sys.argv[1:])
    assert a in (1,5)
    z=audit(a,k,c)
    out=Path(__file__).with_name('audit-fourteen-any-'+'-'.join(sys.argv[1:])+'.json')
    out.write_text(json.dumps(z));print(out.name,z['counts'],'pending',len(z['unsearched']),flush=True)
