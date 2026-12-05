#!/usr/bin/env python3
"""Exact fixed-prefix closure for a supplier plus singleton partner."""
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
A=5**2*7**4*89**2*97**4
S=sum(5**j for j in range(3))*sum(7**j for j in range(5))*sum(89**j for j in range(3))*sum(97**j for j in range(5))
assert A==42091957098930025 and S==62222717238639001
assert [x for x in range(840) if x%24==19 and x%7==6 and x%5==1]==[811]
num=2*S*811;den=3*A*810-2*S*811
assert (num,den)==(100925247361072459622,1358208389327501128)
assert den>0 and num<75*den
rs=[p for p in range(17,75) if prime(p) and p%3==1 and A%p and p not in (11,13)]
assert rs==[19,31,37,43,61,67,73]
for r in rs[:-1]:assert 3*A*r-2*S*(r+1)<0
r=73;d=3*A*r-2*S*(r+1)
assert d==9176453347103327 and d>0
q=(2*S*(r+1))//d+1
assert q==1004 and q%2==0
print('q>=811; relaxed strict partner bound:',num,'/',den,'<75')
print('possible partners:',rs,'all but 73 overshoot as prefixes')
print('r=73: d=',d,'forced supplier q=',q,'composite')
