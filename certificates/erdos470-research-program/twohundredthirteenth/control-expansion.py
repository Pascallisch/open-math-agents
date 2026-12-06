"""Rational controls of the expansion, not searches for true terminal integers."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
N=7
def mul(a,b):
 out={}
 for i,v in a.items():
  for j,w in b.items():
   out[i+j]=out.get(i+j,0)+v*w
 return out
def add(*A):
 out={}
 for a in A:
  for i,v in a.items():out[i]=out.get(i,0)+v
 return out
def sm(a,f,shift=0):return {i+shift:f*v for i,v in a.items()}
def pw(a,n):
 out={0:1}
 for _ in range(n):out=mul(out,a)
 return out
def check(R,D,eta,kappa,excess_code):
 T=2*R
 cats=[1+e+k for e,k in zip(eta,kappa)]
 S=F(excess_code-D*(len(eta)-sum(eta)+comb(R,2)))
 g=S/R
 # T_i=D p_i/C=T+xi_i*t+g*t^2. Normalize the x_i=xi_i/t+g.
 xis=[2*i-(R-1) for i in range(R)]
 X=[{-1:i,0:g} for i in xis]
 U=[]
 for xi in xis:
  a=[F(1,T)]
  for j in range(1,5):
   a.append((-xi*a[-1]-(g*a[-2] if j>=2 else 0))/T)
  U.append({j+2:D*v for j,v in enumerate(a)})
 exact={0:1}
 for i,e in enumerate(cats):
  exact={j:v for j,v in mul(exact,add(*(pw(U[i],n) for n in range(e+1)))).items() if j<N}
 # The true terminal parameter only affects index terms of degree >=8.
 lhs=add(exact,{0:-1,2:-F(D,2),4:-F(D**2,4),6:-F(D**3,8)})
 M3=comb(R,3)+(R-1)*sum(eta)+sum(kappa)
 S1=add(*X)
 S2=add(*(pw(x,2) for x in X))
 S3=add(*(pw(x,3) for x in X))
 S4=add(*(pw(x,4) for x in X))
 L1=add(sm(S1,R-1),*(sm(x,2*e) for x,e in zip(X,eta)))
 L2=add(*(add(pw(x,2),pw(y,2),mul(x,y)) for x,y in combinations(X,2)),
        *(sm(pw(x,2),3*e) for x,e in zip(X,eta)))
 P=add(sm(S2,F(1,T)),sm(L1,F(-D,T)),{0:F(D*D*M3,T)-F(D*D*T*T,8)})
 Q=add(sm(L2,F(D,T*T)),sm(S3,F(-1,T*T)))
 H=sm(S4,F(1,T**3))
 rhs=sm(add({4:-excess_code},sm(P,1,6),sm(Q,1,8),sm(H,1,10)),F(D,T*T))
 assert all(lhs.get(j,0)==rhs.get(j,0) for j in range(N))
checks=0
for R in range(3,6):
 for D in (2,4,5,9):
  for code in product((1,2,3),repeat=R):
   for F0 in (1,27,63):
    check(R,D,[int(e>=2) for e in code],[int(e>=3) for e in code],F0)
    checks+=1
tests=0
for M in (100,1000,10000):
 for F0 in (1,4,27):
  for b_num in (-5,1,6):
   C=M*M
   b=F(b_num*M**3,F0);c=F(7*M**4,F0)
   a=C-b/C-c/C**2
   center=a+b/a+c/a**2-b*b/a**3
   assert abs(center-C)<F(2000,M)
   tests+=1
print('formal index-expansion controls',checks,'exact inverse controls',tests)
