"""Exact all-height envelope and explicit minimal semiperfect subcores."""
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,prod

def is_prime(p):
 return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def rep(p,m):
 return (p**m-1)//(p-1)
M=(3,7,31,127)
TM=F(4,3*(2**13-2))
def tail(L,R):
 a=min(L,R)
 return 1/(1-TM-F(a,a-1)*(F(L,L-1)*F(R,R-1)-1))
def odd(M):
 return prod(F(p+1,p) for p in M)
def all_divisors(fs):
 d=[1]
 for p,e in fs:d=[r*p**j for r in d for j in range(e+1)]
 return d
def witness(fs):
 n=prod(p**e for p,e in fs)
 D=all_divisors(fs)
 E=sum(D)-2*n
 assert E>0 and len(set(D))==len(D)
 ds=sorted((x for x in D if x<n and x<=E),reverse=True)
 for skip in [None,*ds]:
  selected=[];r=E
  for d in ds:
   if d!=skip and d<=r:r-=d;selected.append(d)
   if r==0:break
  if r==0:break
 assert r==0, (n,E,r)
 assert len(selected)==len(set(selected)) and sum(selected)==E and all(0<d<n and n%d==0 for d in selected)
 return n,E,selected

B=odd(M)*tail(317,331)
assert (B.numerator,B.denominator)==(33689350176768,21114691136675)
assert B*F(5,4)<2 and B*F(9,8)*F(11,10)<2
assert F(2,1)/(2-F(5,4)*B)<359
assert odd(M)*tail(19531,rep(113,3))*F(5,4)*F(113,112)<2
# p=7 is treated by the separate exact upper index withholding 3 or 31.
for q in (3,31):
 assert B*F(5,4)*F(49,48)/F(q+1,q)<2
print('foreclosing p7:',witness([(3,1),(5,6),(7,4),(31,1)]))
P=[p for p in range(11,113) if is_prime(p) and p%3==1 and p%5!=4]
print('after coprimality and initial cutoff',P)
closed={}
for p in P:
 S0=set(M)-{p}
 masks=[]
 for r in range(len(S0)+1):
  for S in combinations(sorted(S0),r):
   cap=odd(S)*tail(19531,rep(p,5))*F(5,4)*F(p,p-1)
   if cap>2:masks.append(S)
 minima=[S for S in masks if not any(set(T)<set(S) for T in masks)]
 assert len(minima)<=1
 if minima:
  S,=minima
  closed[p]=S
  print(p,S,'certificate',witness([(r,1) for r in S]+[(5,6),(p,2)]),'supermasks',len(masks))
 else:print(p,'all masks deficient')
assert closed=={13:(3,7),37:(3,7,31),43:(3,7,31),61:M,67:M,73:M,97:M,103:M}

# Upper index budget after all certified subcores are removed.
extra=[]
for p in P:
  A=sorted(set(M)-{p})
  for r in range(len(A)+1):
   for S in combinations(A,r):
    if p in closed and set(closed[p])<=set(S):continue
    v=odd(S)*tail(19531,rep(p,5))*F(5,4)*F(p,p-1)
    extra.append((v,p,S))
assert [p for p in range(113,151) if is_prime(p) and p%3==1 and p%5!=4]==[127]
extra.extend([
 (B*F(5,4),0,()), (B*F(9,8)*F(11,10),0,()),
 (B*F(5,4)*F(49,48)*F(31,32),7,()),
 (odd(M)*tail(19531,rep(127,5))*F(5,4)*F(127**2,127**2-1),127,()),
 (odd(M)*tail(19531,rep(151,5))*F(5,4)*F(151,150),151,()),
])
C,p,mask=max(extra)
assert (C,p,mask)==(F(27905081390484480,13956700063465787),61,(3,7,31))
f=F(100003,100002)
assert C*f**29<2<C*f**30
assert B*F(5,4)*f**31<2
print('weird-candidate odd plus small factor bound',C,'max relaxation at',p,mask)
print('at most 29 large even bases give a deficit at T=100003; fewer than 32 total also give a deficit or a semiperfect subcore')
