from fractions import Fraction as F
from math import isqrt

def treeprod(terms):
    terms=list(terms)
    while len(terms)>1:
        terms=[terms[j]*(terms[j+1] if j+1<len(terms) else 1) for j in range(0,len(terms),2)]
    return terms[0]

Y=906465; S=1693440; D0=119490; C=183
# Upper deficiency/H and H≥Y ensure derivative >0 through the allowed range.
assert 2*F(D0,Y)+F(C,Y)<1
v=F(1050,2)*(1-F(1050+C,Y))
assert 524<v<525
assert all(__import__('math').gcd(k,8064)>1 for k in range(2,5))
assert __import__('math').gcd(8633,8064)==1
Q=S-Y-C
assert Q==786792
N=2_100_000
sieve=bytearray(b'\1')*(N+1);sieve[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if sieve[p]:sieve[p*p::p]=b'\0'*((N-p*p)//p+1)
ps=[p for p in range(Q+1,N+1) if sieve[p]]
assert ps[0]==786803 and ps[89487]==2050987
last=ps[:89487]
A=treeprod(last);B=treeprod(p-1 for p in last)
assert S*A<=2*Y*B and S*A*ps[89487]>2*Y*B*(ps[89487]-1)
print('earlier full-width 906465 cap initial threshold',Q)
print('minimum initial rough support for possible saturation:',89488,'first/last',ps[0],ps[89487])
print('nonminimal deficiency jump needs >=525 bases; rational strict lower bound',v)
