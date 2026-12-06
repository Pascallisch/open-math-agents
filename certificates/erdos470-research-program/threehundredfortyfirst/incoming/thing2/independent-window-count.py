"""Literal prime-prefix and lowest ordered column check for both height floors."""
from math import gcd,isqrt
from pathlib import Path
import json
T=597415;S=597312
def eligible(q):return all(q%m!=m-1 for m in (5,7,13))
def trial(q):return q>1 and all(q%m for m in range(2,isqrt(q)+1))
def ceiling(t,s,e):
    a=1;b=2
    while t*b**e<=s*(b+1)**e+1:b*=2
    while b-a>1:
        x=(a+b)//2
        if t*x**e<=s*(x+1)**e+1:a=x
        else:b=x
    return a
qmax=ceiling(T,S,4)
assert all(104*102*(q+1)>105*101*q for q in range(5801,qmax+1,2))
below=[q for q in range(5801,5851,2) if trial(q) and eligible(q) and gcd(T*q,S*(q+1))==1]
assert below==[5801,5807,5813,5821,5827,5843]
Q=[(q,ceiling(T*q,S*(q+1),3)) for q in range(5851,qmax+1,2)
   if trial(q) and eligible(q) and gcd(T*q,S*(q+1))==1]
Q=[(q,rm) for q,rm in Q if rm>q]
assert len(Q)==1021
R=max(m for _,m in Q); flags=bytearray(b'\1')*(R+1);flags[:2]=b'\0\0'
for p in range(2,isqrt(R)+1):
    if flags[p]:flags[p*p::p]=b'\0'*((R-p*p)//p+1)
counts=[0,0]
for q,rm in Q:
    for r in range(q+2,rm+1,2):
        if not flags[r] or not eligible(r):continue
        t=T*q*r;s=S*(q+1)*(r+1);d=t-s
        if d<=0 or gcd(s,t)!=1:continue
        K=t*s+d
        u=max(r+1,s//d+1)
        if u%2==0:u+=1
        x=d*u-s
        assert x>0
        if x*(x+2*d)>K:continue
        y=3*t*u*(s*(u+1)+1)
        for i,H in enumerate((10**33,3*10**32)):
            if y>H*x:counts[i]+=1
assert counts[0]==146065 and counts[1]>=counts[0]
print('q cap',qmax,'eligible q prefixes',len(Q),'r sieve end',R,'low q support',below)
print('native independently built window counts',counts)
for name,i in (('replay.out',0),('lower-floor-replay.out',1)):
    p=Path(name)
    if p.stat().st_size:
        d=json.loads(p.read_text())
        assert d['windows']==counts[i] and d['secondPrimes']==below and not d['exactHits']
        print(name,{k:d[k] for k in ('windows','empty','factored','nonempty','exact','verifiedPrimes')})
for f in Path('.').glob('erdos470-thing2-b1-second-prime-tail-witnesses-*.json'):
    for p,L in json.loads(f.read_text()):
        assert p==str(int(p))
        assert len({int(q) for q,e,a in L})==len(L)
        assert all(q==str(int(q)) for q,e,a in L)
