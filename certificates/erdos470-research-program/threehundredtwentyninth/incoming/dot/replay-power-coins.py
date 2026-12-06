"""Dot's exact target replay and director partial-power compression."""
from functools import lru_cache
from math import isqrt,prod
import json

@lru_cache(None)
def divisors(n):
    ds=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0: ds.update((d,n//d))
    return tuple(sorted(ds))
@lru_cache(None)
def pf(n):
    f={}
    k=n
    for p in range(3,isqrt(n)+1,2):
        if p*p>k:break
        while k%p==0:
            f[p]=f.get(p,0)+1
            k//=p
    if k>1:f[k]=1
    return f
@lru_cache(None)
def minprime(n):
    return next(iter(pf(n)),float('inf'))
def exact(n,t):
    H=n
    extra=[]
    for p,a in pf(n).items():
        for j in range(1,a+1):
            b=p**j
            if t < b*minprime(n//b):
                H//=p**(a-j+1)
                extra.append((p,j,b))
                break
    return H,extra
def reachable(D,t):
    mask=(1<<(t+1))-1
    bits=1
    for d in sorted(D):
        if d>t:break
        bits=(bits|(bits<<d))&mask
    return bits
count=sharp_gain=partial_gain=0
for n in range(3,1002,2):
    fac=pf(n);D=divisors(n)
    cut={p:p*minprime(n//p) for p in fac}
    for t in range(1,n):
        row=reachable(D,t)
        a={p for p in fac if 3*p>t};b={p for p in fac if cut[p]>t}
        assert a<=b
        sharp_gain+=(a!=b)
        H=n//prod(p**fac[p] for p in a)
        H1=n//prod(p**fac[p] for p in b)
        Hp,C=exact(n,t)
        assert reachable(divisors(H)+tuple(a),t)==row
        assert reachable(divisors(H1)+tuple(b),t)==row
        assert reachable(divisors(Hp)+tuple(d for p,j,d in C),t)==row
        partial_gain+=Hp!=H1
        count+=1
print('all odd targets',count,'sharper prime-cut gains',sharp_gain,'further partial-power gains',partial_gain)
assert (count,sharp_gain)==(250500,100342)
assert reachable(divisors(3)+(5,),15)!=reachable(divisors(75),15)
assert reachable((1,5),25)!=reachable(divisors(125),25)
marks=exact(5005,31)[1]
assert {p for p,j,d in marks}=={5,7,11,13}
from itertools import combinations
assert not any(sum(s) in (30,31) for k in range(3) for s in combinations([5,7,11,13],k))
assert 7+11+13==31
L=350000
sigma=[0]*(L+1)
for d in range(1,L+1,2):
    for n in range(d,L+1,2*d):sigma[n]+=d
found=[]
for n in range(3,L+1,2):
    T=sigma[n]-2*n
    if not 0<T<min(n,8192):continue
    fac=pf(n)
    if any(sigma[n//p]>=2*(n//p) for p in fac):continue
    H,C=exact(n,T)
    if not any(j>1 and d<=T for p,j,d in C):continue
    if not (reachable(divisors(H)+tuple(d for p,j,d in C),T)>>T)&1:continue
    for p,j,d in C:
        if j<=1 or d>T:continue
        S=divisors(H)+tuple(e for _,_,e in C if e!=d)
        if not ((reachable(S,T)>>T)&1):
            found.append(dict(N=n,E=T,H=H,essential=d,factors=fac,coins=C))
    if len(found)>=3:break
print('strictly primitive controls with an essential partial-power coin:',json.dumps(found))
