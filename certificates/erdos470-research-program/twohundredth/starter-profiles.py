"""Exact proper-divisor central intervals for the sole-output-3 small masks."""
import json
from collections import Counter
from pathlib import Path
from math import prod

HERE=Path(__file__).resolve().parent
source=HERE.parent/'hundredninetyninth/sole3-small-support-masks.json'
data=json.loads(source.read_text())
P=data['palette']
masks=data['remaining_deficient_masks']

def ds_of(ps):
    d=[1]
    for p in ps:d += [p*x for x in d]
    d.sort()
    return d

def profile(ds):
    s=0;b=1
    for i,d in enumerate(ds):
        s+=d
        b|=b<<d
        if s>=6000:break
    while True:
        lo=((~b)&((1<<(s//2+1))-1)).bit_length()
        if (2*lo<=s and (i==len(ds)-1 or ds[i+1]>lo)):
            t=s
            for d in ds[i+1:]:
                if d>t-2*lo+1:break
                t+=d
            else:
                vals=[j for j in range(lo+1) if (b>>j)&1]
                assert vals[0]==0 and vals[-1]==lo
                D=max((y-x for x,y in zip(vals,vals[1:])),default=1)
                holes=[j for j in range(6,lo,6) if j%36 in (6,30) and not (b>>j)&1]
                return lo,D,holes,i+1
        if i+1==len(ds) or s>100000:
            return None
        i+=1;d=ds[i];s+=d;b|=b<<d

def main():
    z={};fails=[]
    for mask in masks:
        ps=[p for i,p in enumerate(P) if mask>>i&1]
        h=prod(ps)
        assert 3 in ps
        assert sum(p%3==2 for p in ps)>=2
        assert len(ps)>=3
        d=ds_of(ps)
        assert d[-1]==h
        k=profile(d[:-1])
        if k:
            lo,G,holes,n=k
            s=sum(d[:-1])
            assert s==prod(p+1 for p in ps)-h
            assert 2*lo<=s
            z[mask]=(lo,G,holes,n)
        else:
            fails.append(mask)
    dcount=Counter(k[1] for k in z.values())
    print('complete profiles',len(z),'unresolved',len(fails),'gap histogram',sorted(dcount.items()))
    print('fringe bound max',max(k[0] for k in z.values()))
    print('fringe holes', sorted({e for k in z.values() for e in k[2]}))
    print('masks with a fringe exception',sum(bool(k[2]) for k in z.values()))
    print('unresolved masks',fails)
    (HERE/'starter-profiles.json').write_text(json.dumps(dict(profiles=z,unresolved=fails),separators=(',',':'))+'\n')
if __name__=='__main__':main()
