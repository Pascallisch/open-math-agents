"""Independent literal reconstruction of all ordered windows for three fixed q."""
from math import gcd,isqrt
from pathlib import Path
import json
H=(10**33,3*10**32)
t1,s1=597415,597312
def trial(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def ceiling(t,s,k):
    u=1;v=2
    while t*v**k<=s*(v+1)**k+1:v*=2
    while v-u>1:
        m=(u+v)//2
        if t*m**k<=s*(m+1)**k+1:u=m
        else:v=m
    return u
def allowed(p):return all((p+1)%r for r in (5,7,13))
for q in (5843,5827,5821):
    assert trial(q) and allowed(q) and gcd(t1*q,s1*(q+1))==1
    t0,s0=t1*q,s1*(q+1);hi=ceiling(t0,s0,3)
    a=bytearray(b'\1')*(hi+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(hi)+1):
        if a[p]:a[p*p::p]=b'\0'*((hi-p*p)//p+1)
    counts=[0,0]
    for r in range(q+2,hi+1,2):
        if not a[r] or not allowed(r):continue
        t=t0*r;s=s0*(r+1);d=t-s
        if d<=0 or gcd(t,s)!=1:continue
        u=max(r+1,s//d+1)
        if u%2==0:u+=1
        x=d*u-s
        if x*(x+2*d)>t*s+d:continue
        num=3*t*u*(s*(u+1)+1)
        for i,H0 in enumerate(H):
            if num>H0*x:counts[i]+=1
    assert counts[0]=={5843:31444,5827:47802,5821:59874}[q] and counts[1]>=counts[0]
    print(q,'upper third-prime cap',hi,'exact high/low windows',counts)
    path=Path('q'+str(q))/'lower-floor.out'
    if path.is_file() and path.stat().st_size:
        d=json.loads(path.read_text())
        assert d['windows']==counts[1] and d['secondPrime']==q and not d['exactHits']
        print('completed weaker-floor receipt',q,{k:d[k] for k in ('empty','factored','divisors','exact')})
