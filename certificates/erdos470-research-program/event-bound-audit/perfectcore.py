# Perfect-core exception: algebra check on even perfect cores (illustration of the algebra only; cores are even, so not instances of the odd claim).
# Also: R=2 with a partial block is impossible for odd N; checked by valuation on all partial cuts of odd N<=LIM.
import sys
from math import gcd
from fractions import Fraction
from events import *
def sig(n):
    s=0; d=1
    while d*d<=n:
        if n%d==0:
            s+=d
            if d*d!=n: s+=n//d
        d+=1
    return s
def primes_upto(n):
    s=[True]*(n+1); out=[]
    for i in range(2,n+1):
        if s[i]:
            out.append(i)
            for j in range(i*i,n+1,i): s[j]=False
    return out
def fac_any(d):
    f=[]; m=d; q=2
    while m>1:
        if m%q==0:
            a=0
            while m%q==0: m//=q; a+=1
            f.append((q,a))
        q+=1
    return f
fails=0; checks=0; before=0
P=primes_upto(3000)
small=P[:60]
for d in (6,28,496,8128):
    fd=fac_any(d)
    for p in P:
        if d%p==0: continue
        N=d*p; E=sig(N)-2*N; checks+=1
        if E!=2*d: fails+=1
        if p*sum(x for x in range(1,d) if d%x==0)!=N: fails+=1
        f=fd+[(p,1)]
        if p>max(p2**a2 for p2,a2 in fd):
            U,D,ex,pa,un=state(f,p); before+=1
            if Fraction(U,D)!=2 or pa or len(un)!=1: fails+=1
        for a in (2,3):
            N2=d*p**a; checks+=1
            if sig(N2)-2*N2 < 2*N2//p: fails+=1
    for q in small:
        if d%q==0: continue
        for p2 in small:
            if p2<=q or d%p2==0: continue
            N3=d*q*p2; checks+=1
            if sig(N3)-2*N3 < 2*N3//max(q,p2): fails+=1
print('even-perfect-core algebra: checks',checks,'fails',fails,'cuts before p with R=2 checked',before, flush=True)

LIM=int(sys.argv[1])
spf=list(range(LIM+1)); i=3
while i*i<=LIM:
    if spf[i]==i:
        for j in range(i*i,LIM+1,2*i):
            if spf[j]==j: spf[j]=i
    i+=2
def fs(n):
    f=[]
    while n>1:
        p=spf[n]; a=0
        while n%p==0: n//=p; a+=1
        f.append((p,a))
    return f
pc=0; lost=0; r2=0; r2partial=0
for N in range(3,LIM+1,2):
    fac=fs(N)
    for x in events(fac):
        U,D,ex,pa,un=state(fac,x)
        if U==2*D:
            r2+=1
            if pa: r2partial+=1
        if pa:
            pc+=1; Pp=max(p for p,a in pa); g=gcd(U,D)
            if not ((U//g)%Pp==0 and (D//g)%Pp!=0): lost+=1
            for p,a in pa: assert (p-1)%Pp!=0
            for p,a in ex: assert (p**a)%Pp!=0
print('odd N<=%d: partial cuts'%LIM,pc,'largest partial prime missing from reduced numerator',lost,'R=2 cuts',r2,'R=2 cuts with partial',r2partial)
