"""Independent integer E=3 and outside-table shell check."""
from bisect import bisect_left
from math import gcd,isqrt,prod
from fractions import Fraction
from functools import lru_cache
B=6*10**43;P=100_000
a=bytearray(b'\1')*(P+5000)
a[:2]=b'\0\0'
for p in range(2,isqrt(len(a)-1)+1):
    if a[p]:a[p*p::p]=b'\0'*((len(a)-1-p*p)//p+1)
primes=[p for p in range(5,len(a)) if a[p]]
stop=bisect_left(primes,P)
assert len(primes)-stop>=40
split={1,5,7,11}
def height(s,e):
    return sum(pow(s,j,24) for j in range(e+1))%24 in split and all(
      sum(pow(s,j,q) for j in range(e+1))%q for q in primes
      if q<=503 and q%24 not in split)
L=10001
weights=[]
for p in primes:
    if p>=L:break
    e=next((j for j in range(2,62,2) if height(p,j)),62)
    weights.append(p**e)
weights.sort()
assert weights[6]<L**2
C=prod(weights[:7]);assert C==620940722089805963211025
few=prod(Fraction(p,p-1) for p in primes[:6])
for b,P0 in ((10**34,1000),(10**38,5000),(B,P)):
    k=0;n=1
    while n*P0**2<=b:n*=P0**2;k+=1
    assert b<P0**4*C and few<2*Fraction(P0-1,P0)**k
    print('two-large shell excluded',b,P0,'outside rank cap',k,'max core',b//P0**4)
@lru_cache(None)
def admissible(p,e):
    bad=tuple(q for q in primes if q<=503 and q%24 not in split)
    return ((pow(p,e+1,24*(p-1))-1)%(24*(p-1))//(p-1)) in split and all(
        (e+1)%q if p%q==1 else pow(p,e+1,q)!=1 for q in bad)
# Test the separate local implementation on all heights that can be reached
# at these first ordinary sizes, including both geometric-sum cases.
for p in primes[:30]:
    for e in range(2,49,2):assert height(p,e)==admissible(p,e)
def cap(j,room):
    N,D=1,1
    for p in primes[j:]:
        if N*p*p>room: break
        N*=p*p;D*=p*(p-1)
    return N,D
c=[0]*5
def walk(A,S,j,last):
    c[0]+=1
    if S>=2*A:c[1]+=1;return
    if gcd(A,S)>1:c[2]+=1;return
    room=B//A
    d=2*A-S
    p=(2*A)//d
    if p>last and p%2 and p>=5 and p*p<=room:
        ell=2*A-d*p
        if ell and (S+3*(p-1))%ell==0:
            y=(S+3*(p-1))//ell; ep=0; q=y
            if y<=room:
                while q>1 and q%p==0:q//=p;ep+=1
                if q==1 and ep>=2 and ep%2==0 and (p>=P or admissible(p,ep)):
                    c[4]+=1
                    raise AssertionError((A,S,p,ep,y))
    for i in range(j,stop):
        p=primes[i]
        if p*p*(p+2)**2>room:break
        x,y=cap(i,room)
        if S*x<=2*A*y:c[3]+=1;break
        if S%p==0:continue
        q=p*p;e=2
        while q*(p+2)**2<=room:
            if admissible(p,e):walk(A*q,S*((p*q-1)//(p-1)),i+1,p)
            q*=p*p;e+=2
walk(1,1,0,1)
assert c==[259,0,36,185,0]
print('independent native-scale replay nodes / deficient / gcd / index / terminals:',c)
A,S,p,e,E=21641930246161225,41794981812676281,29,2,1702484797860301
assert (2*A)//(2*A-S)==p and S*(p*p+p+1)-2*A*p*p==E
assert (S+E*(p-1))//(2*A-(2*A-S)*p)==p**e
print('positive general terminal-inversion control at exponent',e)
