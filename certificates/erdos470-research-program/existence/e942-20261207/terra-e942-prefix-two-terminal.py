"""Complete two-fresh-singleton decision for the fixed x=1319 prefix."""
from math import prod,isqrt
G=317**4*631;sg=sum(317**i for i in range(5))*632
P=(1423,1447,1453,1471,1531,1543);x=1319
V=G*prod(P)*x*x;A=104*sg*prod(p+1 for p in P)*(x*x+x+1);C=105*V;d=C-A
assert d>0
lo=A//d+1;hi=(A+isqrt(A*A+d*A))//d
assert (lo,hi)==(161927,323853)
sieve=bytearray(b'\x01')*(hi+1);sieve[0]=sieve[1]=0
for p in range(2,isqrt(hi)+1):
 if sieve[p]:sieve[p*p:hi+1:p]=b'\x00'*((hi-p*p)//p+1)
counts={'r_class':0,'r_prime':0,'integral_s':0,'valid_pairs':0}
for r in range(lo,hi+1):
 if r%3!=1:continue
 counts['r_class']+=1
 if not sieve[r]:continue
 counts['r_prime']+=1
 s,rem=divmod(A*(r+1)-157,d*r-A)
 if rem:continue
 counts['integral_s']+=1
 if s>r:
  # Any integral s would be explicitly returned, so no unproved large-prime test is hidden.
  print('integral terminal requires review',r,s)
  counts['valid_pairs']+=1
assert counts['r_prime']==6531 and counts['integral_s']==counts['valid_pairs']==0
# Real positive-shift planted control with changed coefficients.
a,c,u,v=84,95,11,23
assert a*(u+1)*(v+1)-c*u*v==157
assert ((c-a)*u-a)*v==a*(u+1)-157
print('exact r interval:',lo,hi)
print('counts:',counts)
print('zero integral s; terminal prime bound unrestricted')
