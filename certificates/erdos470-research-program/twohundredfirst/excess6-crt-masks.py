"""All residue classes of W=2^i 3^j on the exact small-prime palette."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import json,runpy
from pathlib import Path

HERE=Path(__file__).resolve().parent
R=HERE.parent
old=json.loads((R/'hundredninetyninth/sole3-small-support-masks.json').read_text())
starter=json.loads((R/'twohundredth/starter-profiles.json').read_text())
P=old['palette']; allmask=(1<<len(P))-1
roots={m for m in map(int,starter['profiles']) if not (m>>(P.index(5))&1)}
assert len(roots)==272

def factor(n):
    z={}
    for q in range(2,n+1):
        e=0
        while n%q==0:n//=q;e+=1
        if e:z[q]=q**e
        if n==1:break
    return z

def logs(p):
    primes=factor(p-1)
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//r,p)!=1 for r in primes))
    out={};v=1
    for j in range(p-1):
        out[v]=j;v=v*g%p
    assert len(out)==p-1
    return out

local=defaultdict(list)
for index,p in enumerate(P):
    if p==3:continue # already known factor of N, not of U
    z=logs(p)
    angles=(4*z[2],4*z[3],2*z[2])
    for ell,d in factor(p-1).items():
        local[ell].append((index,d,angles))

# Each prime-power component acts independently by CRT.
# A factor is present exactly when its bit passes in every component.
components=[]
for ell,r in local.items():
    m=max(d for _,d,_ in r)
    default=allmask ^ sum(1<<idx for idx,_,_ in r)
    allowed=set()
    for i in range(m):
        for j in range(m):
            k=default
            for idx,d,(a,b,c) in r:
                if (a*i+b*j+c)%d==0:k|=1<<idx
            allowed.add(k)
    components.append((ell,allowed))
states={allmask}
for ell,allowed in sorted(components,key=lambda row:-len(local[row[0]])):
    states={v&w for v in states for w in allowed}
    print(ell,len(allowed),len(states),flush=True)
kept=states&roots
print('CRT simultaneous masks',len(states),'five-free candidates',len(roots),'survive',len(kept))
freq={p:sum(bool(m&(1<<i)) for m in kept) for i,p in enumerate(P)}
print('frequency',freq)
(HERE/'excess6-crt-masks.json').write_text(json.dumps({'palette':P,'mask_list':sorted(kept),'states':len(states)},separators=(',',':'))+'\n')
