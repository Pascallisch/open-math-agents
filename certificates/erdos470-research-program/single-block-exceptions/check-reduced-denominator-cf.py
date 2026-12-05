#!/usr/bin/env python3
from math import gcd,isqrt

def fac(n):
 out={};p=2
 while p*p<=n:
  while n%p==0:out[p]=out.get(p,0)+1;n//=p
  p+=1
 if n>1:out[n]=out.get(n,0)+1
 return out

def sigma(n):return __import__('math').prod(sum(p**i for i in range(a+1)) for p,a in fac(n).items())
def divisors(n):return [d for d in range(1,n+1) if n%d==0]
def cf_convergents(num,den):
 terms=[]
 while den:
  q=num//den;terms.append(q);num,den=den,num%den
 a0,a1=0,1;b0,b1=1,0;out=[]
 for q in terms:
  a0,a1=a1,q*a1+a0;b0,b1=b1,q*b1+b0;out.append((a1,b1))
 return terms,out

def search(B,E):
 S=sigma(B);assert B%2 and S<2*B and E>0
 terms,cv=cf_convergents(2*B,S);solutions=[];rows=[]
 for u,v in cv:
  if u*S>=2*B*v:continue
  for g in divisors(E):
   if g%2==0:continue
   y=g*v
   if gcd(B,y)>1 or sigma(y)!=g*u:continue
   M=B*y;SM=S*sigma(y); assert SM<2*M
   t=SM-E
   if t<=0:continue
   for p in fac(t):
    if p==2 or M%p==0 or p*S<4*B*v*v:continue
    L=(p-1)*E+SM;x=L;a=0
    while x%p==0:a+=1;x//=p
    K=p*SM-2*M*(p-1)
    rows.append((y,g,u,v,p,a,K,L))
    if a>=1 and K>0 and L==p**a*K:
     N=M*p**a
     assert sigma(N)-2*N==E
     assert all(sigma(N//q)<2*(N//q) for q in fac(N))
     solutions.append((N,y,p,a))
 print('B,E',B,E,'alpha CF',terms,'convergents',cv)
 print('  candidate power tests',rows,'actual primitive solutions',solutions)
 return solutions
assert search(105,6)==[(442365,11,383,1)]
assert search(399,90)==[(49875,1,5,3)]
# Genuine unitary cancellation and sharp nonunitary counterexample.
N=442365;y=1155;z=383;E=6
g=gcd(y,sigma(y));h=gcd(z,sigma(z))
assert gcd(y,z)==1 and (g,h)==(3,1) and E%(g*h)==0
assert (y//g,sigma(y)//g)==(385,768) and sigma(y)*sigma(z)-2*y*z==E
N=6825;y=15;g=gcd(y,sigma(y));E=sigma(N)-2*N
assert N%y==0 and gcd(y,N//y)>1 and g==3 and E==238 and E%g!=0
assert all(sigma(N//q)<2*(N//q) for q in fac(N))
assert sum([195,39,3,1])==E and all(N%d==0 and d<N for d in [195,39,3,1])
print('unitary example: g=3 divides E=6; nonunitary 6825 example: g=3 does not divide E=238')
print('All finite reduced-denominator checks passed.')
