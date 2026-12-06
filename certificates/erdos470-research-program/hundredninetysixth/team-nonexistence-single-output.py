from fractions import Fraction as F
from math import isqrt

def isprime(n):
 return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def root(n,e):
 lo=0;hi=1<<((n.bit_length()+e-1)//e)
 while lo+1<hi:
  mid=(lo+hi)//2
  if mid**e<=n:lo=mid
  else:hi=mid
 return lo
M=F(1)
for p in [3,7,31,127]:M*=F(p**3+p*p+p+1,p**3)
u=F(4,3*2047);v=F(16,15*2047**2);M/=1-u-v
remaining=[]
for l in range(5,314,2):
 if not isprime(l):continue
 if l%3==2:S=F(4*l,4*l-1)*F(l+2,3*(l*l-1))
 else:S=F(2*l,2*l-1)*F(2,3*(l-1))-(F(1,52) if l==7 else 0)
 tail=F(0);extra=F(1);t=[]
 for d in range(3,l,2):
  if not isprime(d) or (l-1)%d:continue
  e=d-1
  for i in range(1,6*e+1):
   y=l**i;p=root(y,e)
   if p<3 or not p%2 or (p**(e+1)-1)//(p-1)!=y:continue
   ratio=F(y,p**e)
   if (p&(p+1))==0:ratio=max(F(1),ratio/F(p**3+p*p+p+1,p**3))
   extra*=ratio;t.append((p,e,i))
  tail+=F(e,l**6)*F(l,l-1)
 z=S+tail;bound=M*extra*(1+z+z*z/(2*(1-z/3)))
 if bound>=2:remaining.append((l,float(bound),t))
print('remaining',remaining)
