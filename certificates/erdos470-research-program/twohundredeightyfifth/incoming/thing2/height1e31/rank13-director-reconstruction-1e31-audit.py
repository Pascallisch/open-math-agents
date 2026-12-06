"""Independent receipt/coverage check, not a rerun of the transported traversal."""
from pathlib import Path
from math import prod,isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
import json,hashlib
d=Path('.')
P=[n for n in range(101,224,2) if all(n%k for k in range(2,isqrt(n)+1))]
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
K=10**31
prefix='rank13-height10000000000'
wanted=patterns(K); assert len(wanted)==284
given={(int(a),s) for a,s in (line.split() for line in Path(prefix+'-patterns.txt').read_text().splitlines())}
assert wanted==given
groups=defaultdict(list); seen=set(); totals=Counter()
metrics=('nodes','pairPositions','pairIntegral','productPrefixes','productTests','mixedProductPrefixes','mixedProductTests','forwardProductPrefixes','forwardProductTests','forwardProductIntegral','reversedPositions','reversedIntegral')
for a,s,l,h,u,v in (z.split() for z in Path(prefix+'-plan.txt').read_text().splitlines()):
    row=(int(a),s,int(l),int(h),int(u),int(v)); assert row not in seen;seen.add(row)
    assert row[2]<=row[3] and row[4]<=row[5]
    for p in P:
        if row[2]<=p<=row[3]:groups[row[0],s,p].append(row[4:])
    z=d/(prefix+'-'+'-'.join((a,s,l,h,u,v)))
    if row==(2,'11112',101,107,0,0) and not z.with_suffix('.done').exists():
        zz=[Path(str(z)+tag) for tag in ('-pair-masks-float','-pair-masks')]
        with_status=[q for q in zz if q.with_suffix('.done').exists()]
        if with_status:z=with_status[0]
        else:
            wings=defaultdict(list)
            for x in Path(prefix+'-reverse-split-plan.txt').read_text().splitlines():
                aa,ss,ll,uu,ii,jj=x.split(); rr=(int(aa),ss,*map(int,(ll,uu,ii,jj)))
                assert (int(aa),ss)==(2,'11112') and ll==uu and int(ll) in (101,103,107)
                wings[int(ll)].append(tuple(map(int,(ii,jj))))
                q=d/(prefix+'-reverse-split-'+'-'.join(x.split()))
                assert q.with_suffix('.done').read_text().strip()=='0'
                rec=json.loads(q.with_suffix('.out').read_text())
                assert tuple(rec[k] for k in ('a','p','l','u','l2','u2'))==rr
                assert rec['found']==[] and all(not rec.get(m,0) for m in metrics if 'Integral' in m)
                totals.update({k:rec.get(k,0) for k in metrics})
            assert set(wings)=={101,103,107}
            for p0,U in wings.items():
                T=17745*p0;S=35136*(p0+1);D=2*T-S
                u0=max(p0+2,S//D+1)
                def ok(y):return T*y**5<=K and S*(y+1)**3*(y*y+y+1)>=2*T*y**5-6
                U.sort()
                assert U[0][0]==u0 and ok(U[-1][1]) and not ok(U[-1][1]+1)
                assert all(a<=b for a,b in U) and all(b+1==c for (_,b),(c,_) in zip(U,U[1:]))
            continue
    assert z.with_suffix('.done').read_text().strip()=='0'
    r=json.loads(z.with_suffix('.out').read_text())
    assert tuple(r[k] for k in ('a','p','l','u','l2','u2'))==row
    assert r['found']==[] and all(not r.get(m,0) for m in metrics if 'Integral' in m)
    totals.update({k:r.get(k,0) for k in metrics})
assert len(seen)==552 and set(groups)=={(*f,p) for f in wanted for p in P}
for (a,s,p),g in groups.items():
    g.sort()
    if (a,s)==(2,'11111') and p in (101,103,107):
        assert (g[0][0],g[-1][1])==endpoint(p,K)
        assert all(v+1==w for (_,v),(w,_) in zip(g,g[1:]))
    else:assert g==[(0,0)]
assert 2*K*K*(K-2)**3 >199*10**153
print('284 patterns independently reconstructed from ordered block cuts; 552 endpoints and clean receipts; exact N bound checked.')
print(dict(totals))
