"""Exact selected-prefix exclusion of a shared 71 divisor in two true outputs."""
from math import prod,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
G=317**4*631;sg=sum(317**i for i in range(5))*632
P=(1423,1447,1453,1471,1531,1543);x=1319
assert all(prime(v) for v in (317,631,*P,x))
V=G*prod(P)*x*x;A=104*sg*prod(p+1 for p in P)*(x*x+x+1);C=105*V;d=C-A
big=85221620652477540735679734830485444081
assert d>0 and C+157==2*71*big and prime(71)
lo=A//d+1;hi=3*A//d
assert (lo,hi)==(161927,485778) and big>hi+1
assert 283%2==1 and 283%3==1 and 283%71==70
counts={'class':0,'prime':0,'integral_terminal':0,'hits':0}
for r in range(lo,hi+1):
 if r%426!=283:continue
 counts['class']+=1
 if not prime(r):continue
 counts['prime']+=1
 s,rem=divmod(A*(r+1)-157,d*r-A)
 if rem:continue
 counts['integral_terminal']+=1
 if s>r and s%71==70 and prime(s):
  assert A*(r+1)*(s+1)==C*r*s+157
  counts['hits']+=1
assert counts=={'class':760,'prime':184,'integral_terminal':0,'hits':0}
# Positive exact algebra control, unrelated coefficients and support.
a,c,u,v=84,95,11,23
assert a*(u+1)*(v+1)-c*u*v==157
assert ((c-a)*u-a)*v==a*(u+1)-157
print('r lower, upper:',lo,hi,'class mod426: 283')
print('counts:',counts)
print('ECPP proof of the large factor is a separate required replay')
