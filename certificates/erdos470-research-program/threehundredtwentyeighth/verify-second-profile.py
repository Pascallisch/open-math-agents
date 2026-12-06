"""Rebuild b=1 second early lane without the first-run pole-window filter."""
from math import gcd,isqrt,prod
from bisect import bisect_left,bisect_right
from pathlib import Path
from functools import lru_cache
import json

H=3*10**32
x=169
w=13*x-1
Pmax=600_000
ps=bytearray(b'\1')*(Pmax+1)
ps[:2]=b'\0\0'
for p in range(2,isqrt(Pmax)+1):
    if ps[p]:
        k=(Pmax-p*p)//p+1
        ps[p*p::p]=b'\0'*k
def eligible(p):
    return ps[p] and all(p%q!=q-1 for q in (5,7,13))
P=[p for p in range(101,Pmax+1,2) if eligible(p)]
masks=[8,3,5,7,13,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def ceil(a,b):return -((-a)//b)
@lru_cache(None)
def mask(n):
    if n==8:a=range(1,8,2)
    else:a=range(1,n-1 if n in (5,7,13) else n)
    return {((u+v)%n,(u*v)%n) for u in a for v in a}
def narrow(a):
    k=int(a['start']); s=int(a['step']);m=int(a['m']);C=int(a['C'])
    R=(w*k+39)//m;dR=w*s//m
    L=(x*k+3)//C-R-1;dL=x*s//C-dR
    assert (w*k+39)%m==0 and w*s%m==0 and (x*k+3)%C==0 and x*s%C==0
    for n in masks:
        assert n<int(a['lo'])
        if not any(((L+i*dL)%n,(R+i*dR)%n) in mask(n) for i in range(min(n,int(a['fine'])))):
            return n
    return 0
def key(a):return tuple(a[c] for c in ('p','q','r'))
def read(path):
    d={}
    with Path(path).open() as f:
        for line in f:
            if line.startswith('{"lane":"second"'):
                a=json.loads(line)
                assert key(a) not in d
                d[key(a)]=a
    return d
prefix_count=r_count=h_count=0
got={}
for p in P[:bisect_right(P,211)]:
    if 104*(p+1)>105*p:continue
    assert 104*(p+1)!=105*p
    assert 104*(p+1)*14979**4<=105*p*14978**4
    for q in P[bisect_right(P,p):bisect_right(P,14978)]:
        if 104*(p+1)*(q+1)**4<=105*p*q**4:break
        qprod=(p+1)*(q+1)
        cprod=105*p*q
        if 104*qprod<cprod:continue
        assert 104*qprod>cprod
        prefix_count+=1
        M0=cprod*x; S0=(208*x-16)*qprod;d0=2*M0-S0
        if d0<=0 or 6%gcd(2*M0,S0):continue
        def sat(t):return S0*(t+1)**3+6>=2*M0*t**3
        assert not sat(P[-2])
        for i in range(bisect_left(P,max(q+1,S0//d0+1)),len(P)-1):
            r=P[i]
            if not sat(r):break
            r_count+=1
            M=M0*r; S=S0*(r+1); d=2*M-S
            if d<=0 or gcd(2*M,S)!=6:continue
            lo=max(P[i+1],S//d+1)
            hi=(S-d+isqrt((S-d)**2+d*(3*S+6)))//d
            lo|=1
            hi-=1-hi%2
            if lo>hi:continue
            pf=lambda u:u*(S*(u+1)+6)
            df=lambda u:d*u-S
            low_prod=ceil(pf(hi),df(hi))
            high_prod=pf(lo)//df(lo)
            if low_prod>high_prod or M*high_prod<=H:continue
            h_count+=1
            m=cprod*r; C=8*qprod*(r+1)
            kmin=max(ceil(H//x+1-39,w),ceil(m*low_prod-39,w))
            max_w=min((lo+1)*(2*M*lo+6)//df(lo),(hi+1)*(M*hi//6+1))
            kmax=min((m*high_prod-39)//w,(C*max_w-3)//x)
            startclass=-3*pow(x,-1,4*C)%(4*C)
            g=gcd(4*C*w,m)
            z=-39-w*startclass
            if z%g:continue
            F=m//g
            k0=startclass+(4*C)*(z//g*pow(4*C*w//g,-1,F)%F)
            step=4*C*F
            start=kmin+(k0-kmin)%step
            if start>kmax:continue
            a=dict(lane='second',p=p,q=q,r=r,lo=lo,hi=hi,M=M,S=S,d=d,m=m,C=C,start=start,step=step,fine=(kmax-start)//step+1)
            expect={k:(str(v) if k not in ('lane','p','q','r') else v) for k,v in a.items()}
            assert key(expect) not in got
            got[key(expect)]=expect
original=Path('early-crt-states-3e32.ndjson')
if original.exists():
    base=read(original)
    assert got==base,(len(got),len(base),list(got.keys()-base.keys())[:6],list(base.keys()-got.keys())[:6])
survive={k:a for k,a in got.items() if not narrow(a)}
original_survivors=Path('early-crt-surviving-3e32.ndjson')
if original_survivors.exists(): assert survive==read(original_survivors)
assert prefix_count==551 and len(got)==3267 and len(survive)==3264
print('second saturation prefixes',prefix_count,'literal r prime visits before pole cut',r_count,'ordered-height states',h_count)
print('matching exact progression states',len(got),'slots',sum(map(lambda a:int(a['fine']),got.values())))
print('matching 25-modular survivors',len(survive),'slots',sum(map(lambda a:int(a['fine']),survive.values())))
print('excluded',[(k,narrow(a)) for k,a in got.items() if k not in survive])
Path('independent-second-frontier.ndjson').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for k,a in sorted(survive.items())))
