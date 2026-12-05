#!/usr/bin/env python3
from math import isqrt,prod
from itertools import product

def determinant(mat):
 A=[row[:] for row in mat];n=len(A);last=1;sign=1
 for k in range(n-1):
  if A[k][k]==0:
   j=next(i for i in range(k+1,n) if A[i][k]);A[k],A[j]=A[j],A[k];sign=-sign
  pivot=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    x=A[i][j]*pivot-A[i][k]*A[k][j]
    assert x%last==0;A[i][j]=x//last
   A[i][k]=0
  last=pivot
 return sign*A[-1][-1]

def isprime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
a=[25063,9940,-5606,-29820,-14697];b=[4*a[0],3*a[1],2*a[2],a[3]]
mat=[[0]*i+a+[0]*(2-i) for i in range(3)]+[[0]*i+b+[0]*(3-i) for i in range(4)]
r=determinant(mat);assert r%a[0]==0;disc=r//a[0]
factors={2:16,3:4,5:2,7:2,47:2,71:2,173:1,5591:1,174649:1}
assert disc==-prod(p**e for p,e in factors.items()) and all(isprime(p) for p in factors)
assert 25063==71*353 and isprime(353)
print('quartic discriminant and leading-coefficient factorization verified:',disc)

def f(x):return x*x+x+1
def G(xs):return 142*prod(f(x) for x in xs)-283*prod(x*x for x in xs)-3
def deriv(xs):
 y=xs[-1];return 142*(2*y+1)*prod(f(x) for x in xs[:-1])-566*y*prod(x*x for x in xs[:-1])
roots={3:(2,2),11:(1,9),13:(1,11),17:(2,9),19:(1,15),23:(2,18),29:(5,8),31:(1,19),37:(2,8),47:(1,22),71:(1,43),173:(3,168),283:(6,255),353:(6,323),5591:(4,756),174649:(2,165501)}
for ell,xs in roots.items():
 assert isprime(ell) and all(x%ell for x in xs) and G(xs)%ell==0 and deriv(xs)%ell!=0
 print('simple local root',ell,xs)
for ell,xs in [(5,(1,2,3)),(7,(1,1,1,3))]:
 assert all(x%ell for x in xs) and G(xs)%ell==0 and deriv(xs)%ell!=0
 roots2=[(x,y) for x in range(1,ell) for y in range(1,ell) if G((x,y))%ell==0]
 assert roots2==[(1,ell-1),(ell-1,1)]
 assert all(deriv((x,y))%ell==deriv((y,x))%ell==0 for x,y in roots2)
 for size in range(1,len(xs)):
  assert not any(G(t)%ell==0 and deriv(t)%ell!=0 for t in product(range(1,ell),repeat=size))
 print('minimal exceptional tuple',ell,xs,'derivative',deriv(xs)%ell)
assert all(f(x)%283 for x in roots[283])
for b in range(5,16):
 M=2**b;R=143*pow(71,-1,M)%M;x=1;found=None
 for k in range(0,2**(b-2)+1):
  if k%2==0 and x==R:found=k;break
  x=x*3%M
 assert found is not None and R%8==1
print('2-adic group checks at precisions 5..15 passed')
print('All finite checks passed; analytic and extension theorems are separate dependencies.')
