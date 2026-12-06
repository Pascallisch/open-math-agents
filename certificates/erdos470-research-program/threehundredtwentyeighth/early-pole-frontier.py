"""Compute exact possible third-base ranges for the b=1 early saturation lane.
Uses interval endpoints, with no prime enumeration at the third base.
"""
from math import gcd,isqrt
from pathlib import Path
from hashlib import sha256
import json
import sys

H0=int(sys.argv[1]) if len(sys.argv)>1 else 3*10**32
x=169
K=isqrt(6*H0)
def allowed(p):
    return p%5!=4 and p%7!=6 and p%13!=12 and all(p%d for d in range(3,isqrt(p)+1,2))
def upper(f,l=1):
    assert f(l)
    h=l+1
    while f(h):
        l=h;h*=2
    while l+1<h:
        m=(l+h)//2
        if f(m):l=m
        else:h=m
    return l
def may(M,S,l,t):
    return S*(t+1)**l+6>=2*M*t**l

first=[]
second=[]
small=[p for p in range(101,14979,2) if allowed(p)]
for p in small:
    if p>211:break
    P,S=105*x*p,(208*x-16)*(p+1)
    if 104*(p+1)>105*p:
        assert P*2>S and p==101
        hi=upper(lambda t:may(P,S,4,t))
        lo=max(p+2,S//(2*P-S)+1)
        for q in range(lo|1,hi+1,2):
            if allowed(q):first.append((p,q,P*q,S*(q+1)))
    else:
        assert 104*(p+1)*14979**4<=105*p*14978**4
        for q in small:
            if q<=p:continue
            if 104*(p+1)*(q+1)**4<=105*p*q**4:break
            if 104*(p+1)*(q+1)>105*p*q:
                second.append((p,q,P*q,S*(q+1)))
assert len(second)==551
def solve(pair):
    p,q,M,S=pair
    D=2*M-S
    if D<=0 or 6%gcd(2*M,S):return
    lo=max(q+2,S//D+1)
    hi=upper(lambda t:may(M,S,3,t))
    if lo>hi:return
    a=M*(2*S+D); b=M*S-K*D; c=K*S
    f=lambda r:a*r*r+b*r+c
    j=max(lo,min(hi,(-b)//(2*a)))
    if j<hi and f(j+1)<f(j):j+=1
    assert j==lo or f(j)<=f(j-1)
    assert j==hi or f(j)<=f(j+1)
    if f(j)>0: ranges=[(lo,hi)]
    else:
        ranges=[]
        if f(lo)>0:
            l,h=lo,j
            while l+1<h:
                t=(l+h)//2
                if f(t)>0:l=t
                else:h=t
            ranges.append((lo,l))
        if f(hi)>0:
            l,h=j,hi
            while l+1<h:
                t=(l+h)//2
                if f(t)>0:h=t
                else:l=t
            ranges.append((h,hi))
    for l,h in ranges:
        assert f(l)>0 and f(h)>0
    return p,q,M,S,lo,hi,ranges
out=[]
for lane,rows in [('first',first),('second',second)]:
    W=[w for v in rows if (w:=solve(v))]
    R=[w for w in W if w[-1]]
    slots=sum(hi-lo+1 for *_,lo,hi,a in W)
    short=sum(h-l+1 for *_,a in W for l,h in a)
    odd=sum((h+1)//2-l//2 for *_,a in W for l,h in a)
    print(lane,'prefixes',len(rows),'nonempty before pole',len(W),'after',len(R),
          'raw positions',slots,'pole positions',short,'odd positions',odd,
          'largest endpoint',max((h for *_,a in W for l,h in a),default=0))
    out.extend((lane,*w) for w in R)
out.sort()
s=json.dumps(out,separators=(',',':'))
p=Path(__file__).with_name('early-pole-'+str(H0)+'.json')
p.write_text(s+'\n')
print('frontier sha256',sha256((s+'\n').encode()).hexdigest())
