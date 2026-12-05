"""Construct and verify explicit representations of the excess of each reported attainer."""
import json
from math import prod
from pathlib import Path
def cert(d):
    ps,es=d['bases'],d['exponents']
    n=prod(p**e for p,e in zip(ps,es))
    S=prod((p**(e+1)-1)//(p-1) for p,e in zip(ps,es))
    E=S-2*n
    small=[i for i in range(1,min(n,30001),2) if n%i==0]
    cap=min(E,200000)
    rows=[1]
    mask=(1<<(cap+1))-1
    for i in small:rows.append((rows[-1]|(rows[-1]<<i))&mask)
    if E<=cap:
        assert (rows[-1]>>E)&1
    large=[]
    R=E
    while R>cap:
        lim=R-cap//2
        opts=[]
        for shift in range(len(ps)):
            x=1
            for j in range(len(ps)):
                k=(shift+j)%len(ps)
                for _ in range(es[k]):
                    if x*ps[k]>lim:break
                    x*=ps[k]
            if x>30000 and x not in large:opts.append(x)
        if not opts:raise ValueError((d['min_rank'],R))
        large.append(max(opts))
        R-=large[-1]
    assert (rows[-1]>>R)&1,(d['min_rank'],R)
    for j in reversed(range(len(small))):
        if not ((rows[j]>>R)&1):
            R-=small[j]
            large.append(small[j])
    assert R==0 and sum(large)==E and len(set(large))==len(large)
    assert all(0<v<n and n%v==0 for v in large)
    return dict(n=n,excess=E,divisors=large)
cases={}
for filename in ('repeat-rank.jsonl','repeat-no35.jsonl'):
    for line in open(filename):
        d=json.loads(line)
        if d['budget']>2:continue
        z=cert(d);cases[str(z['n'])]=z
print(json.dumps(list(cases.values()),indent=2))
