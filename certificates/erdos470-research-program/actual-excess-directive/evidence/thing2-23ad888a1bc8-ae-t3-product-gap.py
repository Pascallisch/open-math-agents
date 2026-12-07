#!/usr/bin/env python3
"""Thing 2: independently replay sharp prime-power gap and coprime-product bounds."""
from math import gcd, isqrt

def divs(m):
    a=[d for d in range(1,isqrt(m)+1) if m%d==0]
    return a+[m//d for d in reversed(a) if d*d!=m]

def gap(D):
    s=0
    g=0
    for d in D:
        g=max(g,d-s)
        s+=d
    return g

def literal(D):
    a={0}
    for d in D:
        a|={s+d for s in a}
    a=sorted(a)
    return max(y-x for x,y in zip(a,a[1:]))

def bounds(M,T):
    s=sum(divs(M)); g=gap(divs(M)); qs=divs(T)
    ss=0; upper=0
    for t in qs:
        upper=max(upper,t*g-s*ss)
        ss+=t
    lower=max(1,T*g-s*(ss-T))
    return lower,upper

full=equal=shrinks=lits=products=top=0
primes=[2,3,5,7,11,13,17,19,23,29,31]
for M in range(1,151):
    D=divs(M); g=gap(D); s=sum(D)
    if sum(D)<=190:
        assert literal(D)==g
        lits+=1
    for p in primes:
        if M%p==0:continue
        for a in range(1,5):
            N=M*p**a
            got=gap(divs(N))
            assert (got<=g)==((p-1)*g<=s)
            if (p-1)*g>=s:
                assert got==p**a*g-s*(p**a-1)//(p-1)
                equal+=1
            if got<g:shrinks+=1
            if sum(divs(N))<=190:
                assert literal(divs(N))==got
                lits+=1
            full+=1
    for T in range(1,151):
        if gcd(M,T)!=1:continue
        lower,upper=bounds(M,T)
        got=gap(divs(M*T))
        assert lower<=got<=upper<=g*gap(divs(T))
        if lower==upper:top+=1
        products+=1
print('prime-power cases',full,'closed formula zone',equal,'strict reductions',shrinks,'literal checks',lits)
print('coprime products',products,'coincident bounds',top)
for M,T in [(9,35),(45,49),(35,99),(57,77),(45,17),(77,3)]:
    print('control',M,T,'bounds',bounds(M,T),'actual',gap(divs(M*T)))
