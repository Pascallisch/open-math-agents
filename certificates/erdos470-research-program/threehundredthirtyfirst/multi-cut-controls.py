from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,prod
from itertools import combinations
L=400000
sigma=[0]*(L+1)
for a in range(1,L+1,2):
    for N in range(a,L+1,2*a):sigma[N]+=a
@lru_cache(None)
def pf(N):
    d={};n=N
    for q in range(3,isqrt(N)+1,2):
        if q*q>n:break
        while n%q==0:d[q]=d.get(q,0)+1; n//=q
    if n>1:d[n]=1
    return d
def lpf(n):
    return next(iter(pf(n)),float('inf'))
def Ds(n):
    return [d for d in range(1,n+1) if n%d==0]
def subset(D,t):
    S={0}
    for x in D:S|={s+x for s in S if s+x<=t}
    return t in S
def primitive(n):
    return sigma[n]>2*n and all(sigma[n//p]<2*(n//p) for p in pf(n))

odd=three=forced=0
for N in range(3,40001,2):
    f=pf(N);odd+=1
    if len(f)<3:continue
    three+=1
    force=[p for p,a in f.items() if p**a*lpf(N//p**a)+p>sigma[N//p**a]]
    assert len(force)<=1
    forced+=bool(force)

actual=coarse=subsets=pairs=0
for n in range(3,L+1,2):
    if not primitive(n):continue
    E=sigma[n]-2*n;actual+=1
    eligible=[]
    for p,a in pf(n).items():
        Q=p**a;d=2*(n//p)-sigma[n//p]
        assert E==sigma[n//Q]-p*d and d>=1
        soft=Q*lpf(n//Q)+p>sigma[n//Q]
        coarse+=soft
        if soft:assert E<Q*lpf(n//Q)
        for j in range(1,a+1):
            b=p**j;s=lpf(n//b)
            if E<b*s:
                z=F(b*s+p*d,Q)
                eligible.append((p,Q,b,s,z,F(p*d,Q)))
                break
    for k in range(2,len(eligible)+1):
        for rows in combinations(eligible,k):
            H=n//prod(q for p,q,b,s,z,d in rows)
            rhs=sigma[H]**k*prod(q**(k-2)*F(sigma[q],q)**(k-1) for p,q,b,s,z,d in rows)
            assert prod(z for p,q,b,s,z,d in rows)>rhs
            subsets+=1
            if k==2 and H>1:
                t=lpf(H)
                assert all(s<=t for p,q,b,s,z,d in rows)
                assert (t+max(d for p,q,b,s,z,d in rows))**2>sigma[H]**2*prod(F(sigma[q],q) for p,q,b,s,z,d in rows)
                pairs+=1
n=8925;assert primitive(n) and sigma[n]-2*n==6
assert not subset(Ds(357),6) and subset(Ds(357),1)
assert not subset(Ds(357),570) and subset(Ds(357),575)
n=351351;assert primitive(n) and sigma[n]-2*n==18
coins=[1,3,7,9,11,13]
assert [s for i in range(7) for s in combinations(coins,i) if sum(s)==18]==[(7,11)]
assert primitive(945) and sigma[945]-2*945==30 and 27*lpf(35)>=2*35
print('all odd controls',odd,'with >=3 primes',three,'with one coarse forced cut',forced)
print('actual strictly primitive N through',L,actual,'arithmetic forced controls',coarse)
print('actual multi-cut subsets',subsets,'two-cut core-relative tests',pairs)
print('essential coin and simultaneous true-excess examples confirmed')
