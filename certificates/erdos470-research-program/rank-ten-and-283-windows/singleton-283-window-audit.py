"""Independent integer lower bounds for 283-window sieve denominators."""
import math
RVALS=(13,512,12000,331000)
B=max(RVALS)
spf=list(range(B+1))
for p in range(2,math.isqrt(B)+1):
 if spf[p]==p:
  for n in range(p*p,B+1,p):
   if spf[n]==n: spf[n]=p
num=[0]*(B+1); den=[1]*(B+1); num[1]=1
scale=10**15
s=scale
nu_cache={}
for n in range(2,B+1):
 p=spf[n]; m=n//p
 if m%p and 3396%p and num[m]:
  if p not in nu_cache:
   nu_cache[p]=3 if p%3==1 and pow(283,(p-1)//2,p)==p-1 else 1
  nu=nu_cache[p]
  num[n]=num[m]*nu
  den[n]=den[m]*(p-nu)
  s+=scale*num[n]//den[n]
 if n in RVALS:
  print(n,s,'scaled lower bound', f'{s/scale:.15f}')
