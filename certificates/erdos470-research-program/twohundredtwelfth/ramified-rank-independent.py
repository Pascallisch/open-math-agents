"""Independently bracket logs using positive rational series and verify digit bounds."""
from fractions import Fraction as F
from sympy import primerange
from math import prod
Q=10**30
def lo(x):return x.numerator*Q//x.denominator
def hi(x):return -(-x.numerator*Q//x.denominator)
def index_bound(L,other):
    # Distinct formulation of product difference via the two reciprocals.
    c=F(1,L-1);d=F(1,10**800-1)
    tail=F(2,3)*(1+c)*(c+d+c*d)
    tail+=sum(F(1,(1<<j)-2) for j in [13,17,19])+F(4,3*((1<<21)-2))
    return F(131072,82677)*other/(1-tail)

P=list(primerange(100001,517088))
assert P[-1]==517087 and len(P)==33240
def verify(name,C,n,p,s,d):
    z=(2-C)/(2+C)
    a=sum(2*z**j/j for j in range(1,12,2))
    b=a+2*z**13/(13*(1-z*z))
    lower=upper=0
    for i,p_ in enumerate(P[:n],1):
        if i==n:assert upper<lo(a)
        w=F(1,p_)
        t=w+w*w/2
        lower+=lo(t)
        upper+=hi(t+w**3/(3*(1-w)))
    assert lower>hi(b) and P[n-1]==p
    z=s*prod(prod(P[j:min(j+256,n)])**2 for j in range(0,n,256))
    assert 10**(d-1)<z<10**d
    print(name,'certified first crossing',n,p,'minimum digits',d)
assert prod(F(p+1,p) for p in [3,7,31,127])==F(131072,82677)
verify('ordinary',index_bound(317,F(635,634)*F(11,10)),33240,517087,635**316,362771)
verify('base3',index_bound(1093,F(4373,4372)*F(1093,972)),24475,402847,3**6*4373**1092,266618)
