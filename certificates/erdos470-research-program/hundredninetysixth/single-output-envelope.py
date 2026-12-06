"""Exact reciprocal and abundance enclosures with only one odd output prime."""
from fractions import Fraction as F
from math import isqrt,prod
import sys
from sympy import integer_nthroot
def prime(n):
 if n<2:return False
 if n%2==0:return n==2
 return all(n%d for d in range(3,isqrt(n)+1,2))
def sumsig(p,e):
 return (p**(e+1)-1)//(p-1)
clip=int(sys.argv[1]) if len(sys.argv)>1 else 313
K=6
# The first Mersenne candidates, plus all odd lengths at least 11, powers at most 3.
# For j>=11, 1/(2^j-1) <= 2^-j/(1-2^-11).
U=F(1,2048)/(1-F(1,2048))*F(4,3)
V=F(1,2048**2)/(1-F(1,2048))**2*F(16,15)
M=prod(F(sumsig(p,3),p**3) for p in (3,7,31,127))/(1-U-V)
assert M < F(901,500)
def exp_bound(x):
 assert 0<=x<3
 return 1+x+x*x/(2*(1-x/3))
def odd_singletons(l):
 if l%3==2:return F(4*l,4*l-1)*F(l+2,3*(l*l-1))
 out=F(2*l,2*l-1)*F(2,3*(l-1))
 if l==7:out-=F(1,52) # the excluded pair (3,1) yields 55; remove its particular upper bound
 return out
def check(l):
 S=odd_singletons(l)
 assert S<=F(35,342)
 extras=F(1); tail=F(0); counted=[]
 for n in range(3,l,2):
  if (l-1)%n or not prime(n):continue
  e=n-1
  for u in range(1,e*K+1):
   x=l**u;p,exact=integer_nthroot(x,e)
   if exact or p<3 or p%2==0 or sumsig(p,e)!=x:continue
   counted.append((p,e,u))
   fac=F(x,p**e)
   if ((p+1)&p)==0: fac=max(1,fac/F(sumsig(p,3),p**3))
   extras*=fac
  tail+=F(e,l**K)/(1-F(1,l))
 return M*extras*exp_bound(S+tail),counted
maxbound=(F(0),0)
left=[]
for l in filter(prime,range(5,clip+1,2)):
 u,s=check(l)
 if u>maxbound[0]:maxbound=u,l
 print(l,f'{float(u):.9f}',s, 'DEFICIENT' if u<2 else 'NO_EXCLUSION',flush=True)
 if u>=2:left.append(l)
print("max bound",float(maxbound[0]),"at prime",maxbound[1]); print("remaining",left)
