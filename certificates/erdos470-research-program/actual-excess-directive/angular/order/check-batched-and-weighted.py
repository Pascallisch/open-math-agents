"""Exact controls for the marked-event bound and weighted first crossing."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod, gcd

@lru_cache(None)
def block(r,b):
    terms=[r**i for i in range(b+1)]
    total=sum(terms)
    moment=sum(i*v for i,v in enumerate(terms))
    return Fraction(moment-b*total,moment),total,r**b,b+1

weights_checked=0
for factors in combinations_with_replacement([(r,b) for r in (2,3,5,7) for b in (1,2,3)],3):
    S=base=D=1
    for slope,total,power,choices in sorted(block(*x) for x in factors):
        for A in (1,2,5,17):
            B=A*S//base+1
            X=A*S*total
            Y=B*base*power
            if X>=Y:
                lam=-1/slope
                assert X**(lam.numerator+lam.denominator)<Y**lam.numerator*(A+1)**(D*choices*lam.denominator)
                weights_checked+=1
        S*=total; base*=power; D*=choices

def check_events(n,parts,A,B):
    k=2*(B+1)
    events=[]
    for r,b in parts:
        events.append((r,1 if b>=3 else b,r,b))
        if b>=3:
            events.append((r**b,1,r,b))
    events.sort()
    T=U=1
    X=Fraction(1)
    while events:
        mass=sum(Fraction(1,t) for t,*_ in events)
        assert mass>Fraction(1,B*T+1) and X!=Fraction(B,A) and X.denominator<=T
        batch_length=next(j for j,(t,*_) in enumerate(events,1) if t<(B+1)*T*2**j)
        group,events=events[:batch_length],events[batch_length:]
        bound_before=U*2**(batch_length-1)
        for t,w,r,b in group:
            assert t<k**bound_before
            if t!=r or b<=2:
                d=prod(e+1 for q,e in parts if q!=r)
                assert r**b<k**(2*d)
            if b<=2:
                X*=Fraction(block(r,b)[1],r**b)
            elif t==r:
                X*=Fraction(r,r-1)
            else:
                X*=Fraction(r**(b+1)-1,r**(b+1))
            T*=t**w; U*=1+w
        assert T<=k**(U-1)
    assert n<=T<k**(prod(e+1 for _,e in parts)-1)

limit=100000
small=list(range(limit+1))
for p in range(2,int(limit**0.5)+1):
    if small[p]==p:
        for n in range(p*p,limit+1,p):
            if small[n]==n:small[n]=p
counts={}
for A,B in ((1,2),(3,4),(104,105)):
    count=0
    for n in range(3,limit+1,2):
        if gcd(n,B)>1:continue
        v=n;parts=[];s=1
        while v>1:
            p=small[v];e=0
            while v%p==0:v//=p;e+=1
            parts.append((p,e));s*=block(p,e)[1]
        if A*s<=B*n:continue
        if any(A*(s//block(p,e)[1])*sum(p**j for j in range(e))>=B*(n//p) for p,e in parts):continue
        check_events(n,parts,A,B);count+=1
        if (A,B)==(1,2):
            P=max(p for p,e in parts);D=prod(e+1 for p,e in parts)
            assert s**(P+1)<(2*n)**P*2**D
            assert 2**(D-1)-(s-n+1)>=(P-1)*(s-2*n)//2
    counts[(A,B)]=count
print('abstract weighted inequalities checked:',weights_checked)
print('strictly primitive odd controls through',limit,counts)
