"""Check the proof's rational invariants and find a subset certificate from raw divisors."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod

def divisors(n):
    a=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return sorted(set(a+[n//i for i in a]))

def audit(factors, omitted, reverse_ties=False):
    n=prod(p**e for p,e in factors)
    assert all(n%d==0 for d in omitted)
    assert sum(divisors(n))+sum(omitted)==2*n
    events=([(p,'saturate',p) for p,e in factors]
            +[(p**(e+1),'complete',p) for p,e in factors]
            +[(n//d,'reciprocal',0) for d in omitted])
    events.sort(key=lambda e:(e[0],(-1 if reverse_ties else 1)*ord(e[1][0])))
    r=len(factors)
    c=len(omitted)+3*r*Fraction(3,2)**r
    index=Fraction(1)
    s=Fraction(0)
    previous=1
    for h,kind,p in events:
        gap=abs(index+s-2)
        assert Fraction(1,previous)<=gap<=c/h
        assert (index+s).denominator<=previous
        if kind=='saturate':index*=Fraction(p,p-1)
        elif kind=='complete':index*=Fraction(h-1,h)
        else:s+=Fraction(1,h)
        previous*=h
    assert index+s==2 and n<=previous
    return n

examples=[([(3,2),(7,2),(11,2),(13,2)],[819]), ([(3,2),(13,2)],[507,117,39])]
for factors, omitted in examples:
    print('verified n',audit(factors,omitted),'omissions',omitted)
    audit(factors,omitted,True)
# All representations of the deficiency by distinct proper divisors for odd
# squares under 20000, with at most 7 omitted divisors, retaining one per count.
count={}
for t in range(3,142,2):
    n=t*t
    ds=divisors(n)
    deficit=2*n-sum(ds)
    if deficit<1 or deficit>sum(ds[:-1]):continue
    possible=[{0:()}]+[{} for _ in range(7)]
    for d in ds[:-1]:
        for k in range(7,0,-1):
            for s,prev in possible[k-1].items():
                if s+d<=deficit:possible[k].setdefault(s+d,prev+(d,))
    factors=[]
    rem=n
    for p in ds[1:]:
        if rem%p==0:
            e=0
            while rem%p==0:rem//=p;e+=1
            factors.append((p,e))
    for k in (1,3,5,7):
        if deficit in possible[k]:
            audit(factors,possible[k][deficit]);audit(factors,possible[k][deficit],True)
            count[k]=count.get(k,0)+1
print('odd squares <20000, count of integers per omission count',count)
y=3003**2
g=2*y-sum(divisors(y))
possible={0:()}
for d in divisors(y):
    for s,prev in list(possible.items()):
        if s+d<=6*g:possible.setdefault(s+d,prev+(d,))
    if 6*g in possible:break
certificate=possible[6*g]
assert sum(certificate)==6*g and all(y%d==0 for d in certificate)
print('actual cofactor y',y,'6g',6*g,'subset',certificate,'formal terminal',2*y//g+1)
