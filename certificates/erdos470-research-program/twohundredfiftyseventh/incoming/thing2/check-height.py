"""Independent receipt/coverage check, not a rerun of the transported traversal."""
from pathlib import Path
from math import prod,isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
import json,hashlib
d=Path(__file__).with_name('height-data')
P=[n for n in range(101,228,2) if all(n%k for k in range(2,isqrt(n)+1))]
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
K=10**29
prefix='rank13-height100000000'
patterns_wanted=patterns(K)
given={(int(a),s) for a,s in (line.split() for line in (d/(prefix+'-patterns.txt')).read_text().splitlines())}
assert len(patterns_wanted)==173 and given==patterns_wanted
keys=('nodes','pairPositions','reversedPositions','pairIntegral','reversedIntegral')
def count(r):return {k:r[k] for k in keys}
def read(path):
    assert path.with_suffix('.done').read_text().strip()=='0'
    r=json.loads(path.with_suffix('.out').read_text())
    assert r['found']==[] and r['pairIntegral']==r['reversedIntegral']==0
    return r
groups=defaultdict(list); totals=Counter(); all_outer=set(); ndirect=0
omitted=(2,'11111',101,101,5800,6049)
for a,s,l,h,u,v in (line.split() for line in (d/(prefix+'-plan.txt')).read_text().splitlines()):
    row=(int(a),s,int(l),int(h),int(u),int(v))
    assert row not in all_outer
    all_outer.add(row)
    for p in P:
        if row[2]<=p<=row[3]:groups[row[0],s,p].append(row[4:])
    if row!=omitted:
        r=read(d/(prefix+'-'+'-'.join((a,s,l,h,u,v))))
        assert tuple(r[k] for k in ('a','p','l','u','l2','u2'))==row
        totals.update(count(r));ndirect+=1
assert ndirect==317 and omitted in all_outer and len(all_outer)==318
assert set(groups)=={(*f,p) for f in patterns_wanted for p in P}
def check_union(rows,bounds):
    rows.sort()
    assert rows and (rows[0][0],rows[-1][1])==bounds
    assert all(u<=v for u,v in rows)
    assert all(v+1==w for (_,v),(w,_) in zip(rows,rows[1:]))
for (a,s,p),g in groups.items():
    if (a,s)==(2,'11111') and p in (101,103,107):
        check_union(g,endpoint(p,K))
    else: assert g==[(0,0)]
third=defaultdict(list);seen=set()
for row in (d/(prefix+'-hot-plan.txt')).read_text().splitlines():
    p,l,h=map(int,row.split())
    assert (p,l,h) not in seen
    seen.add((p,l,h))
    third[p].append((l,h))
    r=read(d/(prefix+f'-hot-{p}-{l}-{h}'))
    assert tuple(r[k] for k in ('p','l','u'))==(p,l,h)
    totals.update(count(r))
assert len(seen)==198
want={}
for p in range(5800,6050):
    if any(p%k==0 for k in range(2,isqrt(p)+1)):continue
    T=17745*101*p; S=35136*102*(p+1); D=2*T-S
    if D<=0:continue
    u=max(p+2,S//D+1)
    def ok(x):return S*(x+1)**3>=2*T*x**3-6 and T*x**3<=K
    if not ok(u):continue
    a,b=u,u*2
    while ok(b):b*=2
    while b-a>1:
        z=(a+b)//2
        if ok(z):a=z
        else:b=z
    want[p]=(u,a)
assert set(third)==set(want)
for p,g in third.items():check_union(g,want[p])
result=tuple(totals[k] for k in keys)
assert result==(14340131,27338748860,563339802,0,0)
assert 2*K*K*(K-2)**3 > 199*10**143
print('173 independently reconstructed patterns; 318 complete outer windows; 317 direct plus 198 replacement receipts; independent endpoints for',len(want),'second primes')
print(dict(zip(keys,result)))
print('Exact height implication: N > 1.99 * 10^145. Receipt audit only; numerical traversal not repeated.')
