"""Independent bilateral height-gap replay; integer arithmetic throughout."""
from math import isqrt,prod
from collections import Counter
Z=10**227
P=[q for q in range(11,4702,2) if q%3==2 and q not in (23,41) and all(q%d for d in range(3,isqrt(q)+1,2))]
assert len(P)==317
f=lambda q:q*q+q+1

def normalized(prefix, rest):
 return 4*prod(f(q) for q in prefix)*prod(f(q) for q in rest),7*prod(q*q for q in prefix)*prod(q*q for q in rest)

def no_possible_square_convergent(prefix,remain,k):
 W=prod(prefix); S=prod(f(q) for q in prefix)
 ylo=prod(remain[:k]);yhi=prod(remain[-k:]); A=7*W*W; B=4*S
 if Z*B<=2*A*yhi**4:return False
 r,s=A,B;p0,p1=0,1;q0,q1=1,0
 while s:
  a,r2=divmod(r,s);r,s=s,r2
  p0,p1=p1,a*p1+p0;q0,q1=q1,a*q1+q0
  if q1>yhi*yhi:break
  if q1>=ylo*ylo and isqrt(q1)**2==q1:return False
 return True
counts=Counter();stack=[((),P,201)]
while stack:
 fixed,rem,k=stack.pop();counts['visited']+=1
 while True:
  if len(rem)<k:counts['unavailable']+=1;break
  n,d=normalized(fixed,rem[:k])
  if n*Z<=d*(Z-1):counts['deficient']+=1;break
  u,v=normalized(fixed,rem[-k:] if k else [])
  if u*Z>=v*(Z+1):counts['abundant']+=1;break
  if not k or len(rem)==k:raise RuntimeError('possible near-abundant input')
  # An omitted smallest base is optimally replaced by the next base after the first k.
  q=rem[0];t=rem[k]
  if n*q*q*f(t)*Z<=d*f(q)*t*t*(Z-1):
   fixed=fixed+(q,);rem=rem[1:];k-=1
   continue
  if no_possible_square_convergent(fixed,rem,k):counts['convergents']+=1;break
  stack.append((fixed,rem[1:],k))
  stack.append((fixed+(q,),rem[1:],k-1))
  break
print(dict(counts),'frontier',len(stack))
# independent unrestricted checks, bounding missing 11 by the first 201 primes without 11
Pall=[q for q in range(11,7000,2) if q%3==2 and q!=41 and all(q%d for d in range(3,isqrt(q)+1,2))]
A=[q for q in Pall if q!=11][:201]
a,b=normalized((),A);assert a*Z<=b*(Z-1)
B=[q for q in Pall if q!=23][:200]
a,b=normalized((),B);assert a*Z<=b*(Z-1)
assert a*f(4702)*Z<=b*4702**2*(Z-1)
print('palette checks: omit11 rank201, omit23 rank200, and largest>=4702 all deficient beyond gap')
