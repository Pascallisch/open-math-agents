"""Independent finite tests and exact reconstructions for the denominator theorem."""
from math import gcd, isqrt
from collections import Counter

def prime(n):
    return n >= 2 and all(n%k for k in range(2,isqrt(n)+1))
stats=Counter()
for q in filter(prime,range(3,130,2)):
    for e in range(1,9):
        Q=q**e
        L=(Q-1)//(q-1)
        for b in range(3,1200,2):
            for d in range(1,(2*b-1)//q+1):
                D=2*b-d*q
                a=2*b-d
                h=D*L-d
                if h<1 or gcd(a,b)>1 or b%q==0:
                    continue
                stats['positive']+=1
                if h==1 or (d,D)==(1,1):
                    continue
                if (b,d,q,e)==(11,3,7,2):
                    stats['tile_exception']+=1
                    continue
                difference=b*h*q**3-Q*(q**3+q*(q-1)+1)
                assert difference>=0,(q,e,a,b,d,D,h)
                if difference==0:
                    assert (D,h,e,a,2*b)==(1,2,3,q**3-2*q+2,q**3+q**2-q+1)
                    stats['equality_inputs']+=1
                stats['tested']+=1
for t in range(1,51):
    m=2*t+1
    if m%3==0:
        continue
    B=(11**m-1)//10
    assert gcd(B,7*11*19)==1
    terms=[B*x*11**j for j in range(2*t-1) for x in (1,49)]
    tiles=[3]+[2]*((m-3)//2)
    offset=0
    for size in tiles:
        coeffs=[49,49*11,7*11] if size==3 else [49,11]
        terms.extend(x*11**offset for x in coeffs)
        offset+=size
    ambient=49*11**(2*t)*B
    assert offset==m and len(terms)==len(set(terms))
    assert sum(terms)==5*11**(2*t-1)*B
    assert all(0<x<ambient and ambient%x==0 for x in terms)
    stats['divisor_certificates']+=1
print(dict(stats))
