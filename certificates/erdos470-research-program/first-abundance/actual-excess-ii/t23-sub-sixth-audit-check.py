import sympy as s
D,l,J,p,z,w=s.symbols('D l J p z w',integer=True)
B=D*p-l;A=B-D
H=s.expand(D**2*p**3-A*(B*(p-1)-J))
H1=D*(D+l)*p**2+A*((D+l)*p-l+J)
H2=2*D*(D+l)*p**2+(D*(J-l)-(D+l)**2)*p+(D+l)*(l-J)
assert s.expand(H-H1)==0 and s.expand(H-H2)==0
L=2*D*l*p**2+4*l*J*p**2+(D*(J-l)-(D+l)**2)*p+(D+l)*(l-J)
assert s.expand(H-2*l*J*p**3-L-2*p**2*(D**2-l*J*(p+2)))==0
A0=D*p-D-1;B0=D*p-1;q=D*p**2-(D+1)*p+1-D**2
F=s.expand(A0*(1+p+p**2+p**3)*(1+q+q*q)-B0*p**3*q*q)
delq=s.expand(A0*(1+p+p**2+p**3)*(q+1)-B0*p**3*q)
assert s.expand(delq-((D+1)*(D**2-2)+(2*D**2+2*D-1)*p-p**2))==0
poly=s.Poly(s.expand((F-2*B0**3).subs(p,2*D*(D+1)+z).subs(D,w+3)),w,z)
assert all(c>0 for c in poly.coeffs())
assert s.Rational(6,11)*s.Rational(17,3)==s.Rational(34,11)
assert s.Rational(11,6)-s.Rational(22,15)-s.Rational(4,3)<0
assert 1+s.Rational(11,6)-s.Rational(11,15)-s.Rational(8,3)<0
assert s.Rational(11,6)+s.Rational(2,3)-s.Rational(3,2)==1
print('H identities and quartic integer-cancellation polynomial verified')
print('resonant q-deletion identity verified; C-2B³ after D=3+w, p=2D(D+1)+z has',len(poly.coeffs()),'strictly positive coefficients')
print('weighted exponents 17/3 and 34/11 verified')
assert 1+2*s.Rational(7,3)==s.Rational(17,3)
assert 1+s.Rational(7,3)-s.Rational(11,15)-s.Rational(8,3)==-s.Rational(1,15)
assert s.Rational(7,3)+s.Rational(2,3)-s.Rational(3,2)==s.Rational(3,2)
assert s.Rational(3,2)-s.Rational(55,36)==-s.Rational(1,36)
assert s.Rational(17,7)>s.Rational(7,3)
assert s.Rational(3,7)*s.Rational(17,3)==s.Rational(17,7)
print('weighted 7/3 scaling: b>=3, cubic error, quartic dominance, resonance and C exponent pass')
from fractions import Fraction
cubH=Fraction(8,2**72)+Fraction(4,2**24)+Fraction(8,2**240)
cubU=Fraction(1,16)+Fraction(1,2**24)
quartE=Fraction(8,2**40)+Fraction(120,2**160)+Fraction(136,2**60)
assert cubH+cubU<1 and quartE<1
assert Fraction(91,2**50)<1 and Fraction(59,2**10)<1
assert 2*360>60
print('explicit X>=2^360 cubic, quartic integrality, positivity and resonance margins pass')
