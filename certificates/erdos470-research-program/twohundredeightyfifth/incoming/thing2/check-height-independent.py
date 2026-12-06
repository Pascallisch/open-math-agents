"""Independent receipt/coverage check, not a rerun of the transported traversal."""
from pathlib import Path
from math import prod,isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
import json,hashlib
d=Path(__file__).with_name('height1e31')
P=[n for n in range(101,224,2) if all(n%k for k in range(2,isqrt(n)+1))]
def blocks(e):
    stack=[]
    for x in e:
        stack.append((x,1))
        while len(stack)>1 and stack[-2][0]*stack[-1][1]<stack[-1][0]*stack[-2][1]:
            n,j=stack.pop();m,i=stack.pop()
            stack.append((m+n,i+j))
    return [tuple((i,F(m,i)) for m,i in stack)]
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
wanted=patterns(K)
declared={(int(a),s) for a,s in (line.split() for line in (d/(prefix+'-patterns.txt')).read_text().splitlines())}
assert len(wanted)==284 and wanted==declared
groups=defaultdict(list)
seen=set(); totals=Counter()
metrics=('nodes','pairPositions','pairIntegral','productPrefixes','productTests','mixedProductPrefixes','mixedProductTests','forwardProductPrefixes','forwardProductTests','forwardProductIntegral','reversedPositions','reversedIntegral')
done=0
for t in (d/(prefix+'-plan.txt')).read_text().splitlines():
    a,s,l,h,u,v=t.split()
    row=(int(a),s,int(l),int(h),int(u),int(v))
    assert row not in seen and row[2]<=row[3] and row[4]<=row[5]
    seen.add(row)
    for p0 in P:
        if row[2]<=p0<=row[3]:groups[row[0],s,p0].append(row[4:])
    key=prefix+'-'+'-'.join(t.split())
    z=d/key
    if row==(2,'11112',101,107,0,0) and not z.with_suffix('.done').exists():
        z=Path(str(z)+'-pair-masks-float')
    assert z.with_suffix('.done').read_text().strip()=='0'
    r=json.loads(z.with_suffix('.out').read_text())
    assert tuple(r[k] for k in ('a','p','l','u','l2','u2'))==row
    assert not r['found'] and all(not r.get(k,0) for k in metrics if 'Integral' in k)
    totals.update({k:r.get(k,0) for k in metrics});done+=1
    totals.update({k:r.get(k,0) for k in ('multiCalls','multiEmpty','multiFactorSettled','multiProducts','multiUnresolved','multiRejectedScope')})
assert done==552 and set(groups)=={(*f,p) for f in wanted for p in P}
assert sum(totals[k] for k in ('multiFactorSettled','multiProducts','multiUnresolved','multiRejectedScope'))==0
for (a,s,p),g in groups.items():
    g.sort()
    if (a,s)==(2,'11111') and p in (101,103,107):
        assert (g[0][0],g[-1][1])==endpoint(p,K)
        assert all(v+1==w for (_,v),(w,_) in zip(g,g[1:]))
    else:assert g==[(0,0)]
assert 2*K*K*(K-2)**3>199*10**153
print('Independent ordered pool reconstruction: 284 patterns and all 552 exact window receipts; size implication checked.')
print(dict(totals))
# Separately verify the split backup for the last mixed window. Do not add
# its counts to those of the already counted monolithic window.
wings=defaultdict(list)
for line in (d/(prefix+'-reverse-split-plan.txt')).read_text().splitlines():
    a,s,l,h,u,v=line.split()
    row=(int(a),s,int(l),int(h),int(u),int(v))
    assert row[:2]==(2,'11112') and l==h and row[2] in (101,103,107)
    wings[int(l)].append((int(u),int(v)))
assert set(wings)=={101,103,107}
for p,L in wings.items():
    L.sort()
    T,S=17745*p,35136*(p+1)
    lo=max(p+2,S//(2*T-S)+1)
    def feasible(y):
        return T*y**5<=K and S*(y+1)**3*(y*y+y+1)>=2*T*y**5-6
    a,b=lo,lo*2
    assert feasible(a)
    while feasible(b):b*=2
    while b-a>1:
        mid=(a+b)//2
        if feasible(mid):a=mid
        else:b=mid
    assert L[0][0]==lo and L[-1][1]==a
    assert all(u<=v for u,v in L)
    assert all(v+1==u for (_,v),(u,_) in zip(L,L[1:]))
assert sum(map(len,wings.values()))==32
print('All 32 planned last-window refinement boundaries independently checked against both monotone ceilings; split receipts not in the six pinned bundles.')
