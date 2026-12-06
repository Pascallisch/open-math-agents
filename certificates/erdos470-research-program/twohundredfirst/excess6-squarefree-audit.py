"""Independent per-mask CRT existence check and exact squarefree conditions."""
from collections import defaultdict
import json
from pathlib import Path
from math import prod
from fractions import Fraction as F

HERE=Path(__file__).resolve().parent
R=HERE.parent
original=json.loads((R/'hundredninetyninth/sole3-small-support-masks.json').read_text())
P=original['palette']
starters=json.loads((R/'twohundredth/starter-profiles.json').read_text())['profiles']
small_mask_list=[m for m in map(int,starters) if not (m>>P.index(5)&1)]

def factors(n):
    d=2;out={}
    while d*d<=n:
        if n%d==0:
            power=1
            while n%d==0:n//=d;power*=d
            out[d]=power
        d+=1
    if n>1:out[n]=n
    return out

def projected(p,d,ell):
    h=next(x for x in range(2,p) if pow(x,(p-1)//ell,p)!=1)
    t=(p-1)//d
    g=pow(h,t,p)
    assert pow(g,d//ell,p)!=1 and pow(g,d,p)==1
    lookup={};x=1
    for i in range(d):
        lookup[x]=i
        x=x*g%p
    u,v=(lookup[pow(k,t,p)] for k in (2,3))
    return 4*u,4*v,2*u

def fermat(p):
    u,v=((pow(k,p-1,p*p)-1)//p for k in (2,3))
    return (4*u)%p,(4*v)%p,(2*u)%p

groups=defaultdict(list)
for i,p in enumerate(P):
    if p==3 or p%8==5:continue
    for ell,d in factors(p-1).items():
        groups[ell].append((1<<i,d,projected(p,d,ell)))

def compatible(mask,squares):
    if any(mask>>i&1 for i,p in enumerate(P) if p%8==5):return False
    need=sum(1<<i for i,p in enumerate(P) if p!=3 and p%8!=5 and not mask>>i&1)
    acc={0}
    included={p for i,p in enumerate(P) if p!=3 and mask>>i&1}
    ls=set(groups)|(included if squares else set())
    for ell in sorted(ls,key=lambda j:-len(groups[j])):
        square_required=squares and ell in included
        square=fermat(ell) if square_required else None
        local=groups[ell]
        if not local:
            if square_required and all(q%ell==0 for q in square):return False
            continue
        m=max(d for _,d,_ in local)
        have=[(d,c) for bit,d,c in local if mask&bit]
        missing=[(bit,d,c) for bit,d,c in local if not mask&bit]
        wants=sum(bit for bit,_,_ in missing)
        nexts=set()
        for i in range(m):
            for j in range(m):
                if any((a*i+b*j+c)%d for d,(a,b,c) in have):continue
                if square_required and not(sum(a*b for a,b in zip(square,(i,j,1)))%ell):continue
                fails=0
                for bit,d,(a,b,c) in missing:
                    if (a*i+b*j+c)%d:fails|=bit
                nexts.add(fails)
                if fails==wants:break # dominates every other local state
            if wants in nexts:break
        if not nexts:return False
        acc={a|b for a in acc for b in nexts}
    return need in acc

u=[m for m in small_mask_list if compatible(m,False)]
v=[m for m in u if compatible(m,True)]
assert u==json.loads((HERE/'excess6-crt-masks.json').read_text())['mask_list']
print('residue masks',len(u),'squarefree masks',len(v))
print('forced small factors',[p for i,p in enumerate(P) if all(m>>i&1 for m in v)])
print('excluded small factors',[p for i,p in enumerate(P) if not any(m>>i&1 for m in v)])
(HERE/'excess6-crt-squarefree-masks.json').write_text(json.dumps(v,separators=(',',':'))+'\n')
