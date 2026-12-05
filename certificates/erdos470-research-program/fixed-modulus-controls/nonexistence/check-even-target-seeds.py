#!/usr/bin/env python3
from math import isqrt,gcd

def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def powers(n):
 out=[];p=2
 while p*p<=n:
  if n%p==0:
   a=1
   while n%p==0:a*=p;n//=p
   out.append((p,a))
  p+=1
 if n>1:out.append((n,n))
 return out

def crt(pairs):
 x=0;M=1
 for r,m in pairs:
  x+=M*((r-x)*pow(M,-1,m)%m);M*=m;x%=M
 return x,M

def choices(e,M):
 Q=[];P=[]
 for l,a in powers(M):
  if gcd(e-3,l)==1:Q.append((1,a));P.append(((e-3)%a,a))
  else:Q.append((a-1,a));P.append(((1-e)%a,a))
  assert gcd(P[-1][0],l)==gcd(Q[-1][0],l)==1
 return Q,P
for e in range(-20,21,2):
 for M in range(1,101):choices(e,M)
print('local unit choices checked: even targets -20..20, moduli 1..100')

def seed(e,M):
 Q,P=choices(e,M); qr,_=crt(Q);pr,_=crt(P)
 q=next(n for n in range(max(3,abs(e)+1,M+1)|1,10000000,2) if n%M==qr and prime(n))
 r,step=crt([(pr,M),(1,q)]) if M>1 else (1,q)
 low=max(q*q+q+2,abs(e)+1)
 p=r+max(0,(low-r+step-1)//step)*step
 while not prime(p):p+=step
 B=p*q*q;S=(p+1)*(q*q+q+1);E=S-2*B
 assert p>q*q+q+1 and q>abs(e) and p%q==1
 assert S<2*B and gcd(B,S)==1 and (E-e)%M==0
 return e,M,q,p,B,E
for e,M in [(2,72),(6,144),(8,35),(12,210),(0,45),(-2,64)]:print('seed',seed(e,M))
print('All finite seed checks passed; extension theorem is a separate dependency.')
