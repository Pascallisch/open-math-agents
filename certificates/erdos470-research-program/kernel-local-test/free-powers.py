"""Exact excess with prescribed odd kernel and a fixed count of new even powers."""
from collections import Counter
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import argparse,json
from sympy import factorint, isprime, primerange

@lru_cache(65536)
def block(p,e):
    v=p**e
    return v,(p*v-1)//(p-1)

def solutions(kernel, donor, count, target=2, initial=None):
    support=tuple(int(p) for p in factorint(kernel))
    pending=tuple((p,3,4) if donor==p else (p,1,2) for p in support)
    if initial is not None:
        pending=initial
    stats=Counter()
    hits=set()
    def visit(n,s,known,blocks,remain,last):
        stats['nodes']+=1
        if not blocks and not remain:
            if s-2*n==target:hits.add(tuple(sorted(known)))
            return
        if len(blocks)==1 and remain==0:
            p,e,step=blocks[0]
            # (s*p-2*n*(p-1)) p^a = s+target*(p-1).
            num=s+target*(p-1); den=s*p-2*n*(p-1)
            if den>0 and num%den==0:
                x=num//den; v=0
                while x and x%p==0:x//=p;v+=1
                if x==1 and v>=e and (v-e)%step==0:
                    hits.add(tuple(sorted(known+((p,v),))))
            return
        x,y=n,s
        for p,e,_ in blocks:
            t,z=block(p,e);x*=t;y*=z
        current=y-2*x
        if current>=target:
            if current==target and not remain:
                hits.add(tuple(sorted(known+tuple((p,e) for p,e,_ in blocks))))
            return
        if not blocks and current>=0:
            # Perfect prefix: a fresh prime power already makes the new excess
            # at least s (and an even exponent of at least two gives at least 4s).
            if s>=target:return
            raise ValueError('perfect prefix outside the stated search domain')
        den=2*n*prod(p-1 for p,_,_ in blocks)
        num=s*prod(p for p,_,_ in blocks)
        assert den!=num
        if den>num:
            if not remain:return
            # 1-(1-1/q)^t <= t/q bounds the first of the remaining bases.
            upper=(remain*den-1)//(den-num)
            low=last+1
            if not blocks and remain==1:
                d=2*n-s
                upper=min(upper,(2*n-1)//d)
                low=max(low,(2*n-d-target+d-1)//d)
            for q in primerange(low,upper+1):
                q=int(q)
                if kernel%q and n%q:
                    visit(n,s,known,blocks+((q,2,2),),remain-1,q)
            return
        # The limiting ratio on the existing blocks is above two.
        # Raising all their exponents eventually gives excess > target.
        # Every possible solution therefore fixes at least one exponent below
        # this finite box, with a unique first such coordinate.
        assert blocks
        highs=[]
        k=1
        while True:
            x,y=n,s
            highs=[e+k*step for p,e,step in blocks]
            for (p,_,_),top in zip(blocks,highs):
                t,z=block(p,top);x*=t;y*=z
            if y-2*x>target:break
            k*=2
        advanced=[]
        for i,(p,e,step) in enumerate(blocks):
            tail=tuple(advanced)+blocks[i+1:]
            for f in range(e,highs[i],step):
                v,z=block(p,f)
                visit(n*v,s*z,known+((p,f),),tail,remain,last)
            advanced.append((p,highs[i],step))
    visit(1,1,(),pending,count,2)
    for hit in hits:
        n=prod(p**e for p,e in hit)
        assert len(hit)==len(set(p for p,e in hit))
        assert prod(block(p,e)[1] for p,e in hit)==2*n+target
    return sorted(hits),stats
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('rank',type=int)
    parser.add_argument('--limit',type=int,default=250000)
    parser.add_argument('--rows',type=Path,required=True)
    opt=parser.parse_args()
    counter=Counter();found=[]
    for line in opt.rows.read_text().splitlines():
        u,p=map(int,line.split())
        if u>opt.limit:continue
        hits,stats=solutions(u,p,opt.rank)
        counter.update(stats);counter['rows']+=1
        if hits:found.append([u,p,hits]);print('CANDIDATE',u,p,hits,flush=True)
    print(json.dumps(dict(rank=opt.rank,limit=opt.limit,counts=dict(counter),hits=found)))
