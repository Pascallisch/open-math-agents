"""Exact finite exception certificates for the small pure repunit's order."""
from math import isqrt,gcd
cap=15991
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def R(p,q):return (p**q-1)//(p-1)
def strip(a,d):
 assert a%d==0
 while a%d==0:a//=d
 return a
def same_support(x,y):
 g=gcd(x,y)
 if g==1:return False
 for z in (x,y):
  while (h:=gcd(g,z))>1:z//=h
  if z>1:return False
 return True
P=[p for p in range(3,cap+1,2) if prime(p)]
assert 3**9>cap
count=0;rows=[];square=[];pure=[]
for q in (3,5,7):
 for x in P:
  A=R(x,q)
  if A>cap:break
  if A<=313 or not prime(A):continue
  count+=1
  W=R(x**q,q)
  for p in P:
   if p==x or p%A==1 or pow(p,q,A)!=1:continue
   assert p>=A and p%A!=1
   U=strip(R(p,q),A)
   if U<=1:continue
   rows.append((q,x,A,p,U,gcd(U,W)))
   if same_support(U,W):square.append((q,x,A,p,U,gcd(U,W)))
   for y in P:
    if y in (x,p):continue
    if R(y,3)>U:break
    for d in range(3,U.bit_length()+1,2):
     B=R(y,d)
     if B>U:break
     if B<=313 or not prime(d) or B==A or U%B:continue
     if strip(U,B)==1:pure.append((q,x,A,p,y,d,B))
print('short pure outputs at or below bound',count)
print('distinct shared-order cases',len(rows))
for row in rows:print(*row)
print('square candidates',square)
print('three-prime-length candidates',pure)
