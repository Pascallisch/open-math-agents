#!/usr/bin/env python3
from math import gcd, isqrt
M=945
D=[d for d in range(1,M+1) if M%d==0]
b=sum(D);delta=b-2*M
assert (b,delta)==(1920,30)
P=lambda x,k:delta*x*x+b*x+b-k
assert all(P(x,30)==30*(x+1)*(x+63) for x in (-1,0,1,11,137))
assert all(P(x,2)%3==1 for x in range(3))
Delta=b*b-4*delta*(b-2)
assert Delta==3456240 and isqrt(Delta)**2!=Delta
assert delta*delta-delta+1<2*M
x=2*M-delta
assert (x-2)**2<Delta<x*x
for mod in (2,3,5,7,8,9,11,16,25,101):
 assert gcd(-1,mod)==1 and P(-1,30)%mod==0
print('M',M,'sigma',b,'delta',delta,'k=2 discriminant',Delta,'blocking modulus 3')
print('k=30 factor 30*(X+1)*(X+63); root −1 works for every modulus')
