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


for a in (1,2):
 for t in (0,1,2):
  p=3; xx=sp.Poly(x,x,modulus=p); yy=sp.Poly(a*x+t,x,modulus=p)
  Fp=finpoly(xx,312,p)*finpoly(yy,312,p); Lp=(xx*yy)**312
  T=fin_inverse(Lp,Fp,p)
  for j in (1,2):
   if (a*j+t)%3==0: continue
   lam=-int(T.eval(j))%3
   w=T+lam*Fp
   gg=w.gcd(w.diff())
   print(a,t,j,lam,w.degree(),gg.degree(),flush=True)
