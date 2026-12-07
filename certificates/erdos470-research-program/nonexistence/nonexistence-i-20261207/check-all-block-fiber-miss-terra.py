"""Exact physical controls for II's semiperfect-conditional fiber bound."""
from math import isqrt
def divs(n):
 a=[];b=[]
 for d in range(1,isqrt(n)+1):
  if n%d==0:
   a.append(d)
   if d*d!=n:b.append(n//d)
 return a+b[::-1]
def hit(n,E,p):
 bits=1
 for d in divs(n)[:-1]:
  if d<=E and d%(p*p):bits|=bits<<d
 return bool(bits>>E&1)
n=23082885;E=246
assert sum(divs(n))-2*n==E
w=[127,105,9,5]
assert sum(w)==E and len(w)==len(set(w)) and all(n%d==0 and d<n for d in w)
assert not hit(n,E,3) and 9%9==0
assert n==3**2*5*7*127*577
assert sum(divs(70))-140==4 and all(not hit(70,4,p) for p in (2,5,7))
print('PASS: odd p=3 miss with same-E witness; all 70 fibers miss')
