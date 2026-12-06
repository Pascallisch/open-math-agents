"""Exact rounded endpoint and parity controls for the R1 return."""
from math import isqrt
total=0; original=[]; reverse=[]
for p in range(2,36):
 M=p*p*(p+1)+p
 q_max=(p-1+isqrt((p-1)**2+4*(M-1)))//2
 for q in range(2,max(q_max,p-1)+1):
  if q==p:continue
  if q>p:
   assert (q-p)*(q+1)<p*p*(p+1)
   total+=1
  T=(p*q)**2
  e=(p*p+p+1)*(q*q+q+1)-T
  if (T-1)%e==0:
   (original if q>p else reverse).append((p,q,1+(T-1)//e))
 assert (q_max+1-p)*(q_max+2)>=p*p*(p+1)
assert total==2744 and not original and reverse==[(8,2,2),(27,3,3)]
print('small wedge', total, original, reverse)
for M in range(1,20000,2):
 S=sum(d+(0 if d*d==M else M//d) for d in range(1,isqrt(M)+1) if M%d==0)
 assert S%4!=2 or M%4==1
print('10,000 odd parity controls passed')
