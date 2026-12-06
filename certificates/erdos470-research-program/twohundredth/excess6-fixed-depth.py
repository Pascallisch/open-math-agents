"""Exact terminal inversion; 5-free sole-3 squarefree excess 6, every height."""
from functools import lru_cache
from collections import Counter
from pathlib import Path
from math import prod
import json,sys

HERE=Path(__file__).resolve().parent
P=json.loads((HERE.parent/'hundredninetyninth/sole3-small-support-masks.json').read_text())['palette']
profiles=json.loads((HERE/'starter-profiles.json').read_text())['profiles']
base=[]
for mask in map(int,profiles):
    ps=[p for i,p in enumerate(P) if mask>>i&1]
    if 5 not in ps:base.append((mask,prod(ps),prod(p+1 for p in ps)))
assert len(base)==272

@lru_cache(None)
def candidates(high):
    z=[]
    u=2
    while u<=high+1:
        v=u
        while v<=high+1:
            q=v-1
            if q>5000 and pow(2,q-1,q)==1 and pow(3,q-1,q)==1:z.append(q)
            v*=3
        u*=2
    return sorted(z)

def smooth(q):
    u=q+1
    for r in (2,3):
        while u%r==0:u//=r
    return u==1 and q%2==1

def run(ranks):
    for total in range(1,ranks+1):
        stats=Counter();out=[]
        for mask,H,S in base:
            def rec(h,s,low,remaining,seq):
                stats[total-remaining]+=1
                d=2*h-s
                if remaining==1:
                    q,r=divmod(s-6,d)
                    if not r and q>low and smooth(q):
                        stats['smooth_final']+=1
                        if pow(2,q-1,q)==1 and pow(3,q-1,q)==1:
                            assert 2*h*q+6==s*(q+1)
                            out.append((mask,seq+(q,),h*q))
                    return
                q=low+1
                while s*(q+1)**remaining>2*h*q**remaining:q*=2
                for p in candidates(q-1):
                    if p<=low or d*p<=s:continue
                    rec(h*p,s*(p+1),p,remaining-1,seq+(p,))
            rec(H,S,5000,total,())
        print(total,sorted(stats.items(),key=lambda v:str(v[0])),len(out),out[:10],flush=True)
        if out:break
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 6)
