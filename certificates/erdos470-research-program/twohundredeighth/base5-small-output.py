"""Exact exclusion of both odd outputs <=19530 for an even base-5 block."""
from math import isqrt
U=19530
def prime(p):
 return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def divisors(n):
 return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})
def rep(p,m):
 return (p**m-1)//(p-1)
D={}
for l in range(317,U+1,2):
 if not prime(l):continue
 order=next(d for d in divisors(l-1) if pow(5,d,l)==1)
 # Allowed order if a divisor of an odd prime or odd prime square >=7.
 if not (order>=7 and (prime(order) or isqrt(order)**2==order and prime(isqrt(order)))):continue
 v=1
 while pow(5,order,l**(v+1))==1:v+=1
 D.setdefault(order,[]).append((l,v))
last=0
for n,opts in sorted(D.items()):
 fs=list(opts)
 q=isqrt(n)
 if q*q==n:fs+=D.get(q,[])
 F=1
 for l,v in fs:
  d=n//q if (q*q==n and pow(5,q,l)==1) else 1
  # Here n/d is the order, and d equals quotient n/order.
  while d%l==0:
   d//=l;v+=1
  F*=l**v
 # Valuations independently checked on the exact repunit.
 r=rep(5,n)
 rest=r
 for l,_ in fs:
  while rest%l==0:rest//=l
 assert r==F*rest,(n,fs)
 assert rest>1,(n,r,fs)
 last=n
print('all eligible orders',len(D),'largest',last,'none had full supported divisor sum')
print('at least one odd output of the number is >=19531 if base 5 has even exponent')
