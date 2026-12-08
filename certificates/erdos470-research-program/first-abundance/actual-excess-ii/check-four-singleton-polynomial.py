"""Independent symbolic reconstruction of the four singleton-menu coefficients."""
import sympy as s
P,x,j=s.symbols('P x j')
L=P/3; D=x-P
rows=[((2,4,8),100,419,s.Rational(-55000,62217)),
      ((-2,2,4),100,299,s.Rational(-5000,50697)),
      ((-2,2,8),292,635,s.Rational(-42632,377397)),
      ((-2,4,8),292,1427,s.Rational(-298424,1854729))]
for cs,a,b,j0 in rows:
    k=3-sum(cs); W=3*D+9-k
    H=s.prod(x+c for c in cs); S=s.prod(x+c+1 for c in cs)
    t=L-1+(9*L*(L-1)+j)/W
    F=s.Poly(s.cancel(18*W*((L-1)*S*(t+1)-L*H*t-L-D/6)),P)
    assert F.degree()==2 and s.expand(F.coeff_monomial(P**2)-(a*x+b))==0
    z=-s.Rational(b,a)
    assert s.solve(F.coeff_monomial(P).subs(x,z),j)==[j0]
    print(cs,'quadratic=',a*x+b,'exceptional j=',j0)
