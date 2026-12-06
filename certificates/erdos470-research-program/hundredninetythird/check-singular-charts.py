"""Independent exact rational and characteristic-three checks for the two-chart proof."""
import sympy as sp
from itertools import product
x=sp.Symbol("x")
P=sp.Poly
R=sp.Rational
def f(z,n): return sum(z**i for i in range(n+1))
def gp(z,n,l=3):
 q=P(1,x,modulus=l)
 for _ in range(n): q=q*z+1
 return q
def mod3(a):
 top,bottom=map(int,sp.fraction(a))
 assert bottom%3, a
 return top*pow(bottom,-1,3)%3
cases=0
for n in (2,4,6,8):
 for A,C,t in product((3,9,6),(1,2,5),(1,2)):
  if sum(t**i for i in range(n+1))%3==0: continue
  a=R(A,C); y=a*x+t
  F=P(f(x,n)*f(y,n),x,domain=sp.QQ)
  L=P((x*y)**n,x,domain=sp.QQ)
  T=sp.invert(L,F)
  S,require=(L*T-1).div(F); assert require.is_zero
  red=P.from_list([mod3(u) for u in T.all_coeffs()],x,modulus=3)
  for u in S.all_coeffs(): mod3(u)
  assert red==P(pow(t,-n,3)*x,x,modulus=3)
  cases+=1
print("rational singular-chart inverse/quotient controls",cases)
xx=P(x,x,modulus=3); f312=gp(xx,312)
for lam in (1,2):
 h=xx+lam*f312
 w=(xx-1)*h
 assert xx*w.diff()-313*w==xx**2+lam
 print("lambda",lam,"degree",h.degree(),"derivative gcd degree",h.gcd(h.diff()).degree())
 assert h.gcd(h.diff()).degree()==0
