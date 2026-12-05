#!/usr/bin/env python3
from collections import deque
from math import gcd,isqrt,prod

def determinant(mat):
 A=[r[:] for r in mat];last=1;sign=1
 for k in range(len(A)-1):
  if A[k][k]==0:
   j=next(i for i in range(k+1,len(A)) if A[i][k]);A[k],A[j]=A[j],A[k];sign=-sign
  pivot=A[k][k]
  for i in range(k+1,len(A)):
   for j in range(k+1,len(A)):
    v=A[i][j]*pivot-A[i][k]*A[k][j];assert v%last==0;A[i][j]=v//last
   A[i][k]=0
  last=pivot
 return sign*A[-1][-1]
def pmul(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def quartic(B,S,T,c):
 P=B*c*c;V=S*(c*c+c+1);f=[1,1,1]
 a=[V,V,V-2*P];b=[V,V,V];d=[V-T,V,V]
 z=[x-4*y for x,y in zip(pmul(b,b),pmul(a,d))]
 if z[-1]==0:return z,0
 aa=list(reversed(z));bb=[aa[i]*(4-i) for i in range(4)]
 mat=[[0]*i+aa+[0]*(2-i) for i in range(3)]+[[0]*i+bb+[0]*(3-i) for i in range(4)]
 r=determinant(mat);assert r%aa[0]==0
 return z,r//aa[0]
for B,S,T,expected in [(3,4,2,469654673817600),(1,1,2,-84787200),(5,6,6,-8427035827372032),(1,1,3,-740710656)]:
 coeff,D=quartic(B,S,T,1);assert D==expected and coeff[-1]!=0
 print('sample quartic',B,S,T,'c',1,'discriminant',D)

def closure(ell,K):
 m=ell**K;units=[a for a in range(1,m) if gcd(a,ell)==1]
 seen={(1,1)};queue=deque([(1,1)])
 while queue:
  U,V=queue.popleft()
  for a in units:
   z=(U*a*a%m,V*(a*a+a+1)%m)
   if z not in seen:seen.add(z);queue.append(z)
 return seen
states=closure(5,1)
assert any((4*V-6*U-2)%5==0 for U,V in states)
print('B=3,T=2,ell=5 reachable states:',len(states),'target reachable')
states=closure(3,1)
assert all((V-2*U)%3!=0 for U,V in states)
assert 13*57-2*441==-141 and -141%3==0
print('B=1,T=0,ell=3: no unit state; nonunit input 441 is a local countercontrol')
# B=3,T=6,ell=7: (1) is a root; after padding the −1 derivative vanishes but u=3 is a unit derivative.
f=lambda x:x*x+x+1
xs=[1,-1]+[3]*6;U=prod(x*x for x in xs);V=prod(f(x) for x in xs)
Dminus=12*U-4*V;Du=4*(V//f(3))*7-12*(U//3)
assert (4*V-6*U-6)%7==0 and Dminus%7==0 and Du%7==3
xs[2]=17
assert (4*prod(map(f,xs))-6*prod(x*x for x in xs)-6)%49==0
print('ell=7 padding: D_minus=0, D_u=3 mod7; u lifts from 3 to 17 mod49')

def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
B,S,T=43,44,6;u=5
assert gcd(u,2*S)==1 and (2*B*u*u+T-S)%(2*S)==0
q,r,e,L=181,4351601,26,3784
assert prime(q) and prime(r) and q*q%(2*S)==u*u%(2*S) and gcd(q*q+q+1,L)==1
assert r%L==1 and r%q==q-1 and e%2==0 and e>0
N=B*q*q*r**e;SN=S*(q*q+q+1)*sum(r**i for i in range(e+1))
assert SN<2*N and gcd(N,SN)==gcd(B,T)==1 and (SN-2*N-T)%L==0
print('adjustable-exponent seed: B=43, q=181, r=4351601, exponent=26, digits',len(str(N)))
print('All finite checks passed; local-global and extension theorem dependencies are separate.')
