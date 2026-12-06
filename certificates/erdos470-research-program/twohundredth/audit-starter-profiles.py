"""Independent sparse interval-merging verification of every starter profile."""
from functools import lru_cache
from heapq import merge
from math import prod
from pathlib import Path
import json

d=Path(__file__).resolve().parent
masks=json.loads((d.parent/'hundredninetyninth/sole3-small-support-masks.json').read_text())
profiles=json.loads((d/'starter-profiles.json').read_text())
P=masks['palette']
assert set(map(int,profiles['profiles']))==set(masks['remaining_deficient_masks'])
assert not profiles['unresolved']

@lru_cache(None)
def region(coins):
    r=((0,0),)
    for c in coins:
        new=[]
        for a,b in merge(r,((u+c,v+c) for u,v in r)):
            if new and new[-1][1]+1>=a:
                q,e=new[-1];new[-1]=(q,max(e,b))
            else:new.append((a,b))
        r=tuple(new)
    return r

nroots=set()
for m,(g,D,holes,j) in profiles['profiles'].items():
    ps=[p for i,p in enumerate(P) if int(m)>>i&1]
    nroots.add(len(ps))
    H=prod(ps)
    ds=sorted(prod(p for i,p in enumerate(ps) if k>>i&1) for k in range((1<<len(ps))-1))
    assert len(ds)==len(set(ds)) and ds[-1]<H and all(H%u==0 for u in ds)
    s=sum(ds[:j])
    r=region(tuple(ds[:j]))
    assert any(lo<=g and hi>=s-g for lo,hi in r)
    u=0
    for a,b in r:
        if a>g:break
        assert a-u<=D
        u=b
    for c in ds[j:]:
        assert c<=s-2*g+1
        s+=c
    assert s==prod(p+1 for p in ps)-H
    assert (s-2*g+1)*500>=499*H
    if j<len(ds):assert ds[j]>g
    assert holes==[v for v in range(6,g,6) if v%36 in (6,30)
                   and not any(lo<=v<=hi for lo,hi in r)]
print('independent interval audit:',len(profiles['profiles']),'masks; minimum starter rank',min(nroots),'maximum',max(nroots))
