#!/usr/bin/env python3
"""Small-prime local pruning for the single inherited E10 core box."""
from math import gcd,isqrt
P=(5,7,11,13,17,19,29,31);d=32395;E=10
floor=[1,6,7,6,2,3,6,1];free=[False,True,True,True,False,False,True,False]
primes=[p for p in range(2,10001) if all(p%q for q in range(2,isqrt(p)+1))]
def prime(n):return n>=2 and all(n%k for k in range(2,isqrt(n)+1))
def sigma(p,e):return (p**(e+1)-1)//(p-1)
def square_test(A,E,r,k,odd):
 M=r**k;g=gcd(A,M)
 if E%g:return False
 z=M//g
 if z==1:return True
 T=(-E//g)*pow(A//g,-1,z)%z
 if r==2 and odd:
  return T%min(z,8)==1
 if T==0:return True
 v=0
 while T%r==0:T//=r;v+=1
 if v%2:return False
 if r==2:return T%min(z//(r**v),8)==1
 return pow(T%r,(r-1)//2,r)==1

def local(ex,on):
 forced={}
 for p,e,t in zip(P,ex,on):
  if t and e%2==0:continue
  val=sigma(p,1 if t else e)
  for r in primes:
   if val==1:break
   while val%r==0:forced[r]=forced.get(r,0)+1;val//=r
 for r,k in forced.items():
  h=ex[P.index(r)] if r in P else 0;s=int(d%r==0);v=max(0,(h-s+1)//2)
  if not square_test(2*d*r**(2*v),E,r,k,True):return False,(r,k)
 return True,None

assert local(floor,free)[0], 'Inherited E10 box must not be pruned without refinement'
expected={7:[12,16,18,22,30],11:[],13:[6,8,12,18,26,30,34],29:[18,22,30]}
for ax in (1,2,3,6):
 good=[];reasons=[]
 for e in range(floor[ax],38,2):
  ex=floor.copy();on=free.copy();ex[ax]=e;on[ax]=False
  ok,why=local(ex,on)
  if ok and P[ax]==11 and e in (13,33):
   r={13:45319,33:264793}[e]
   assert prime(r) and sigma(11,e)%r==0 and d%r!=0
   assert pow((-5*pow(d,-1,r))%r,(r-1)//2,r)==r-1
   ok=False;why=(r,1)
  if ok:good.append(e)
  else:reasons.append((e,why))
 print('base',P[ax],'possible finite exponents',good,'rejected by',reasons)
 assert good==expected[P[ax]]
# A genuine positive E36 integer and its true kernel satisfy the same congruences.
N=2205;sig=4446;x=21;d0=5;E0=36
assert N==d0*x*x and sig==2*N+E0
for r,k in ((2,1),(3,2),(13,1),(19,1)):
 assert prime(r) and sig%(r**k)==0 and (2*d0*x*x+E0)%(r**k)==0
 assert square_test(2*d0,E0,r,k,True)
print('positive control N=2205 E=36 passed')
