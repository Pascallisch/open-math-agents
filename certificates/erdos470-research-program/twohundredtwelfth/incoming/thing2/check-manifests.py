"""Independent receipt/coverage check, not a rerun of the transported traversal."""
from pathlib import Path
from math import prod,isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
import json,hashlib
d=Path(__file__).with_name('decoded-evidence')
P=[n for n in range(101,230,2) if all(n%k for k in range(2,isqrt(n)+1))]
def blocks(e):
    res=[]
    for cuts in product((0,1),repeat=3):
        ix=[0]+[i+1 for i,v in enumerate(cuts) if v]+[4]
        b=[tuple(e[a:z]) for a,z in zip(ix,ix[1:])]
        slope=[F(sum(w),len(w)) for w in b]
        if any(a<c for a,c in zip(slope,slope[1:])):continue
        if not all(all(sum(w[:j])<=j*s for j in range(1,len(w)))
                   for w,s in zip(b,slope)):continue
        res.append(tuple((len(w),s) for w,s in zip(b,slope)))
    assert res
    return res
def minval(a,e):
    T=105*13**a;S=208*13**a-16;D=2*T-S
    m=sum(e[1:])
    pool=blocks(e[1:])
    vals=[]
    for p in P:
        if D*p<=S:continue
        budget=F(D*p-S,m*S*(p+1))
        possibilities={T*p**e[0]*prod((1/(s*budget))**sumw for (w,s),sumw in
            zip(g,(int(s*w) for w,s in g))) for g in pool}
        assert len(possibilities)==1
        vals.extend(possibilities)
    return min(vals)
def comp(n,k):
    if k==1:
        yield (n,);return
    for j in range(1,n-k+2):
        for z in comp(n-j,k-1):yield (j,*z)
def patterns(K):
    r=set();a=2
    while minval(a,(1,)*5)<K:
        n=5
        while minval(a,(n-4,1,1,1,1))<K:
            for e in comp(n,5):
                if minval(a,e)<K:r.add((a,''.join(map(str,e))))
            n+=1
        a+=2
    return r
def endpoint(p,K):
    T=17745*p;S=35136*(p+1);D=2*T-S
    u=max(p+2,S//D+1)
    def ok(r):return S*(r+1)**4>=2*T*r**4-6 and T*r**4<=K
    assert ok(u)
    q=u;h=u*2
    while ok(h):h*=2
    while h-q>1:
        mid=(h+q)//2
        if ok(mid):q=mid
        else:h=mid
    return (u,q)
for name,K,np,nr,counts in (
    ('30000',3*10**25,36,170,(21202295,13949939,5918672488,0)),
    ('100000',10**26,52,186,(33761533,23450005,5497664699,0)),
):
    prefix=f'rank13-height{name}'
    patt=patterns(K);assert len(patt)==np
    given={(int(a),s) for a,s in (line.split() for line in (d/(prefix+'-patterns.txt')).read_text().splitlines())}
    assert given==patt
    starts={}
    for line in (d/(prefix+'-plan.txt')).read_text().splitlines():
        a,s,l,h,u,v=line.split()
        key=(int(a),s,int(l),int(h),int(u),int(v))
        assert key not in starts
        starts[key]=line.split()
    assert len(starts)==nr
    groups=defaultdict(list)
    summary=json.loads((d/(prefix+'-summary.json')).read_text())
    assert len(summary)==nr
    def ik(row):return tuple(int(row[k]) if k!='p' else row[k] for k in ('a','p','l','u','l2','u2'))
    lookup={ik(r):r for r in summary}
    assert lookup.keys()==starts.keys()
    counters=Counter()
    for (a,s,l,h,u,v),path in starts.items():
        z=d/(prefix+'-'+'-'.join(path))
        assert z.with_suffix('.done').read_text().strip()=='0'
        r=json.loads(z.with_suffix('.out').read_text())
        assert r==lookup[a,s,l,h,u,v] and not r['found']
        counters.update({n:r.get(n,0) for n in ('nodes','last','pairPositions','pairIntegral')})
        for p in P:
            if l<=p<=h:groups[a,s,p].append((u,v))
    assert set(groups)=={(*f,p) for f in patt for p in P}
    for (a,s,p),g in groups.items():
        if (a,s)==(2,'11111') and p in (101,103,107):
            g.sort()
            assert (g[0][0],g[-1][1])==endpoint(p,K)
            assert all(u<=v for u,v in g)
            assert all(v+1==w for (_,v),(w,_) in zip(g,g[1:]))
        else:assert g==[(0,0)]
    assert tuple(counters[k] for k in ('nodes','last','pairPositions','pairIntegral'))==counts
    print(name,'patterns',np,'receipts',nr,'counts',counts)
wheel=sum(__import__('math').gcd(i,2730)==1 and __import__('math').gcd(i+1,5*7*13)==1 for i in range(2730))
assert wheel==330
assert 2*(3*10**25)**2*(3*10**25-2)**3 > 485*10**125
assert 2*(10**26)**2*(10**26-2)**3 > 199*10**128
print('wheel residues',wheel,'digit implications exact')
