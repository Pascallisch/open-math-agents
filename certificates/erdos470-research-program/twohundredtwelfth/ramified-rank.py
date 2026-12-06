"""Index saturation with distinct prime bases, fixed-point exact comparisons."""
from fractions import Fraction as F
from math import isqrt,prod
from itertools import count
# All loose tails are rounded in the direction increasing the abundance.
def tail(L,R):
    TM=sum((F(1,2**j-2) for j in (13,17,19)),F(0))+F(4,3*(2**21-2))
    u=min(L,R)
    TN=F(2,3)*F(u,u-1)*(F(L,L-1)*F(R,R-1)-1)
    return prod(F(p+1,p) for p in (3,7,31,127))/(1-TM-TN)

ordinary=tail(317,10**800)*F(635,634)*F(11,10)
base3=tail(1093,10**800)*F(4373,4372)*F(1093,972)
assert ordinary<base3<2
scale=10**30
cap=600000
s=bytearray(b'\1')*(cap+1)
s[:2]=b'\0\0'
for p in range(2,isqrt(cap)+1):
    if s[p]:s[p*p::p]=b'\0'*((cap-p*p)//p+1)
assert not s[100001] and not s[100002] and s[100003]
allP=[p for p in range(100003,cap+1,2) if s[p]]
def mul(xs):
    if len(xs)<2:return prod(xs)
    j=len(xs)//2
    return mul(xs[:j])*mul(xs[j:])
def calc(name,C,small):
    a=C.numerator*scale//C.denominator
    b=-(-C.numerator*scale//C.denominator)
    P=[]
    for p in allP:
        lb,ub=a,b
        a=a*p//(p-1)
        b=-(-b*p//(p-1))
        P.append(p)
        if b>=2*scale:
            assert a>2*scale
            break
    else:raise ValueError("raise the certified sieve cap")
    assert ub<2*scale
    z=mul(P)**2*small
    d=int((z.bit_length()-1)*0.30103)
    while z<10**d:d-=1
    while z>=10**(d+1):d+=1
    assert 10**d<z<10**(d+1)
    print(name,'upper index bound',float(C))
    print('large blocks minimum',len(P),'largest base minimum',P[-1],'last below',P[-2])
    print('previous interval',lb,ub,'crossing interval',a,b,'scale',scale)
    print('minimum digits',d+1)
    return len(P),P[-1],d+1
a=calc('ordinary',ordinary,635**316)
b=calc('base3',base3,3**6*4373**1092)
print('unconditional in ramified family',*(min(x,y) for x,y in zip(a,b)))
