"""Exact controls for the odd resultant and two small-field reductions."""
from math import gcd
import sympy as sp
from sympy.polys.galoistools import gf_gcdex,gf_rem
from sympy import ZZ
x=sp.Symbol('x')
def F(v,k):
 return sum(v**j for j in range(k+1))
def finpoly(v,k,p):
 g=sp.Poly(1,x,modulus=p)
 for _ in range(k): g=g*v+1
 return g

def fin_inverse(l,f,p):
 a=[int(c)%p for c in l.all_coeffs()]; b=[int(c)%p for c in f.all_coeffs()]
 inv,_,g=gf_gcdex(a,b,p,ZZ)
 assert g==[1]
 inv=gf_rem(inv,b,p,ZZ)
 return sp.Poly.from_list(inv,x,modulus=p)

exact=0; arithmetic=0
for a,b,c,d in [(1,0,1,2),(1,0,3,2),(3,1,5,3),(1,0,1,-2),(7,0,3,4)]:
 for u,v in [(1,1),(1,2),(2,2),(2,4),(3,2),(3,3),(4,4)]:
  l=sp.Poly((a*x+b)**u*(c*x+d)**v,x)
  f=sp.Poly(F(a*x+b,u)*F(c*x+d,v),x)
  D=abs(int(l.resultant(f)))
  assert D%2==1
  if a==c==1 and b==0:
   assert D==abs(int(F(d,v)**u*F(-d,u)**v))
  p=(sp.invert(l,f)*D).to_exact(); Q,R=(l*p-D).div(f)
  assert R.is_zero and p.degree()<f.degree() and Q.degree()<l.degree()
  assert all(coef.q==1 for coef in p.all_coeffs()+Q.all_coeffs())
  if u==v and u>=2:
   assert (p-sp.Poly((a*x+b)**2,x)).set_modulus(2).is_zero
  if (u,v)==(2,4):
   assert int(p.eval(1-b))%2==0
  for j in range(5,95):
   q,r=a*j+b,c*j+d
   if q==r or q==2 or r==2 or not (sp.isprime(q) and sp.isprime(r)):continue
   L,Fv,Pt=map(int,(l.eval(j),f.eval(j),p.eval(j)))
   if gcd(L,Fv)!=1: continue
   for U in range(1,31,2):
    if gcd(U,L)!=1:continue
    S=int(sp.divisor_sigma(U)); delta=2*U*L-S*Fv
    Jn=2*D*U-delta*Pt
    assert Jn%Fv==0
    J=Jn//Fv
    if delta%4==0:
     assert (J*Fv)%4==2
     if Fv%2: assert J%4==2
     else: assert Fv%4==2 and J%2==1
    if u==v and delta%2: assert J%2==1
    arithmetic+=1
  exact+=1
print('integer Bezout controls',exact,'exact divisor-sum congruences',arithmetic,flush=True)
for shift in (0,1):
 p=2; a=sp.Poly(x+shift,x,modulus=p)
 l=a**624; f=finpoly(a,312,p)**2
 assert (l*(a**2)-1).rem(f).is_zero
print('e=312 mod 2 controls pass in both affine parity classes',flush=True)
expected={(1,0):(0,1,2),(1,1):(2,2,0),(1,2):(0,2,2)}
for a in (1,2):
 for d in (0,1,2):
  p=3; xx=sp.Poly(x,x,modulus=p); yy=sp.Poly(a*x+d,x,modulus=p)
  f=finpoly(xx,312,p)*finpoly(yy,312,p); l=(xx*yy)**312
  T=fin_inverse(l,f,p)
  assert (l*T-1).rem(f).is_zero
  vals=tuple(int(T.eval(j))%3 for j in range(3)); allowed=tuple(j for j in (1,2) if (a*j+d)%3 and vals[j]==0)
  if a==1: assert vals==expected[a,d]
  assert allowed==((2,) if (a,d)==(2,1) else ())
  print('mod 3',a,d,'T',vals,'remaining unit cuts',allowed,flush=True)
