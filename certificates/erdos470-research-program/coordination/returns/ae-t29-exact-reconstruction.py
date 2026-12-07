#!/usr/bin/env python3
"""Thing 2: independent trial-division verification of the T29 examples."""
from fractions import Fraction
from math import gcd, isqrt, prod

def f(n):
    assert n>=1
    o={}
    for p in range(2,isqrt(n)+1):
        if p*p>n: break
        while n%p==0:
            o[p]=o.get(p,0)+1
            n//=p
    if n>1:o[n]=o.get(n,0)+1
    return o

def prime(n):
    return n>1 and f(n)=={n:1}

def sig(p,a):return sum(p**e for e in range(a+1))

def recover(A,h,ex,cap=None,banned=()):
    """Given exact exceptional exponents, reconstruct the complete square tail."""
    assert A%3 and gcd(A,h)==1
    E=prod(p**a for p,a in ex.items())
    F=prod(sig(p,a) for p,a in ex.items())
    known=set(ex)
    if known.intersection(banned) or (cap and any(sig(p,a)>cap for p,a in ex.items())):
        return None
    R=Fraction(A*E,h*F)
    facU,facV=f(R.numerator),f(R.denominator)
    T=E
    def take(p):
        nonlocal T,R
        if p in known or p in banned or (cap and sig(p,2)>cap):
            return False
        known.add(p)
        T*=p*p
        R*=Fraction(p*p,sig(p,2))
        return True
    for r in sorted(set(facU)|set(facV)):
        if r%3!=2: continue
        e=facV.get(r,0)-facU.get(r,0)
        if e not in (0,2) or (e==2 and not take(r)):return None
    fixed3=ex.get(3,0)
    vF=f(F).get(3,0)
    vh=f(h).get(3,0)
    if not fixed3 and (vF+vh>0 or R!=1):
        if not take(3):return None
        fixed3=2
    k=fixed3-vF-vh
    if k<0:return None
    while R>1 and k>0:
        den=f(R.denominator)
        if not den or any(r%3!=1 or r in known or r in banned for r in den):
            return None
        if not take(min(den)):return None
        k-=1
    return T if R==1 and k==0 else None

for ex,st in [
    ({3:4},[5,7,11]),({7:4},[3,5,11]),({5:4},[3,7,13]),({11:4},[3,7,13]),
    ({3:6,7:4},[5,11,13,19]),({7:4,11:6},[3,5,13,19]),({7:4},[5,11]),
]:
    m=prod(p**a for p,a in ex.items())*prod(p*p for p in st)
    S=prod(sig(p,a) for p,a in ex.items())*prod(sig(p,2) for p in st)
    R=Fraction(S,m)
    assert recover(R.numerator,R.denominator,ex)==m
    print("PLANTED",ex,st,m,str(R))

def crossing(D,p,q):
    assert 2*D*(D+1)<=p and D*p%4==3
    assert q==D*p*p-(D+1)*p+1-D*D
    assert prime(p) and prime(q)
    B=D*p-1;A=B-D;h=B//2; XY=p**3*q*q
    C=A*sig(p,3)*sig(q,2)-B*XY
    assert 0<C<min(A*sig(p,3),A*sig(q,2))
    return A,h,(B*XY+C-1)//C
D,p,q=23,65609,99002865119
A,h,L=crossing(D,p,q)
assert (A,h)==(7*73*2953,3*251501)
M=251501;assert prime(M)
W=isqrt(isqrt(L))
while sig(W,4)>L:W-=1
assert W==873584 and sig(W,4)<=L<sig(W+1,4)
roots=[w for w in range(1,3*M,3) if sig(w,4)%M==0]
assert roots==[112897,338572,641104,667933]
all_odd=[w for w in range(7,W+1,6) if sig(w,4)%M==0]
assert all_odd==[112897,667933] and all(not prime(w) for w in all_odd)
print("LITERAL",p,q,A,h,L,W,M,roots,[(r,f(r)) for r in all_odd])
D,p,q=91,17761,28704591719
A,h,L=crossing(D,p,q)
assert f(h)=={3:1,5:4,431:1} and recover(A,h,{5:4},L,(p,q)) is None
print("FORCED",p,q,A,h,L,"w=5","no completion")
