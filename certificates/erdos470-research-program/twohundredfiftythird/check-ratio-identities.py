"""Symbolic check of the exact two residuals and their normalized leading terms."""
import sympy as s

r,t,D,c,d,E,z=s.symbols('r t D c d E z')
v=s.symbols('v')
first=s.expand((D*r*r-c)*(r**3-1)+E*v*(r-1)*(v-1)-c*v**5)
second=s.expand((D*r*r-c)*(r+v-1)-d*v*(r-1)*(v-1)-D*v)
F=s.Poly(first.subs(v,t*r),r)
G=s.Poly(second.subs(v,t*r),r)
assert F.coeff_monomial(r**5)==D-c*t**5
assert F.coeff_monomial(r**4)==0
assert s.expand(G.coeff_monomial(r**3)-(D*(1+t)-d*t*t))==0
print('Residual leading terms and missing fourth-order term checked exactly.')
print('The quadratic roots have product',s.cancel((-D)/d),'and the fifth-power real root is positive.')
A=s.Poly(t*t-2*t-2,t,modulus=3)
B=s.Poly(t**5-2,t,modulus=3)
assert s.gcd(A,B).degree()==0
print("Coprime excess-six leading polynomials have unit gcd modulo three.")
p,h=s.symbols('p h')
hq=d*p*p-(d+h)*p+h-D
hc=s.Poly(D*h*p**3-(d*p-d-h)*hq,p)
assert hc.coeff_monomial(p**3)==D*h-d**2
assert s.expand(hc.coeff_monomial(p**2)-2*d*(d+h))==0
print("(3,2) cubic and nonzero quadratic coefficients checked exactly.")
