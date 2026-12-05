#!/usr/bin/env python3
from math import isqrt

def divisors(n):
 return sorted({x for d in range(1,isqrt(n)+1) if n%d==0 for x in (d,n//d)})
def facts(H):
 ds=divisors(H);s=sum(ds);bits=1
 for d in ds:bits|=bits<<d
 P=[i for i in range(s+1) if (bits>>i)&1]
 return ds,s,bits,max(y-x for x,y in zip(P,P[1:]))
H,q,N=315,11,3465
D,S,P,delta=facts(H)
assert S==624 and S<2*H and delta==6
assert all((P>>i)&1 for i in range(3,307))
assert q*delta<=306-2
for prime,deficiency in ((3,6),(5,138),(7,54),(11,6)):
 d=N//prime; assert 2*d-sum(divisors(d))==deficiency>0
assert N==H*q and sum(divisors(N))-2*N==558
A=[3,5,15];B=[5,7,9,15,21,35,45,63,105]
assert all(x in D for x in A+B)
assert q*sum(A)+sum(B)==558
print('positive control H,q,S,Δ,E',H,q,S,delta,558)
print('row witness',A,B)
H,q,N=135,7,945
D,S,P,delta=facts(H)
run=best=1
for i in range(1,S+1):
 run=run+1 if (P>>i)&1 and (P>>(i-1))&1 else 1
 best=max(best,run)
assert delta==30 and best==28 and q*delta>best
assert sum(divisors(N))-2*N==30
for prime in (3,5,7):
 d=N//prime; assert sum(divisors(d))<2*d
print('countercontrol H,q,Δ,max_run,E',H,q,delta,best,30)
