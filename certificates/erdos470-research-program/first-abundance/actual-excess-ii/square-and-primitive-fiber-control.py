#!/usr/bin/env python3
from math import isqrt

def divs(n):
 out=set()
 for k in range(1,isqrt(n)+1):
  if n%k==0:out|={k,n//k}
 return sorted(out)
def sigma(n):return sum(divs(n))
def subs(ds,limit):
 s={0}
 for d in ds:s|={x+d for x in tuple(s) if x+d<=limit}
 return s
N=342225; E=sigma(N)-2*N
assert N==3**4*5**2*13**2 and E==1983
assert [2*(N//p)-sigma(N//p) for p in (3,5,13)]==[1230,4032,136]
w=[5,9,15,25,27,39,45,65,75,81,117,135,169,195,225,351,405]
assert sum(w)==E and len(set(w))==len(w) and all(N%d==0 and d<N for d in w)
h=N//3**4;C=subs(divs(h),E);K=E//3
X={j for j in range(K+1) if E-3*j in C}; Y={j for j in C if j<=K}
assert (len(X),len(Y),len(X&Y),K+1)==(85,128,16,662)
u=[5,13,25,169,325,845];v=[1,5,25,169]
assert sum(u)==1382 and sum(u+[1])==1383 and 3*sum(v)==600
assert all(h%d==0 for d in u+v)
assert 1382+600<E and 1383+600==E
N=23082885;E=sigma(N)-2*N;h=N//9
assert E==246
assert [2*(N//p)-sigma(N//p) for p in (3,5,7,127,577)]==[1183662,1538818,824358,2838,138]
C=subs(divs(h),E);K=E//3
X={j for j in range(K+1) if E-3*j in C}; Y={j for j in C if j<=K}
assert not X&Y and (len(X),len(Y),K+1)==(11,16,83)
w=[127,105,9,5]
assert sum(w)==E and len(set(w))==len(w) and all(N%d==0 and d<N for d in w)
print('PASS: square odd-excess fiber, support counts, and separate primitive p=3 fiber miss')
