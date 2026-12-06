"""Symbolic discriminants and completed squares for the twin bounds."""
import sympy as s
p,k,j,X,w,r,d,a,c,v=s.symbols('p k j X w r d a c v')
K=k*(p-1)
F=(p*X-1)/(p-1)
base=4*k*r**2-14*k-F*(8*K*(r+2)-j*X)
poly=(4*K*p*p-p*j)*X*X+(8*K*p+j)*X+2*K
assert s.cancel((p-1)*base.subs(r,w+p*X-1)-4*K*w*w+poly)==0
D=s.discriminant(poly,X)
assert s.expand(D-(j*j+24*K*p*j+32*K*K*p*p))==0
assert s.expand(s.discriminant(D,j)-448*K*K*p*p)==0
print('fixed-prime quartic completion and both discriminants exact')

F2=p*p+p+1; yy=2*(p+1)*r+2*F2
P=2*(r+1)**2-1; Q=2*r*r-7
Z=4*F2**2-2*(p+1)*(8*p*p+p+1)
assert s.expand(k*yy*yy-k*Z-d*p*p*F2*(p+1) -(p+1)*(2*k*(F2*P-p*p*Q)-d*p*p*F2))==0
co=[3,-206,6480,-107606,942720,-2287040,552960,401408]
h=s.Poly.from_list(co,gens=a).as_expr()
assert s.expand(s.discriminant(Z+a*p*p*F2*(p+1),p)-8*h)==0
rs=[int(h.subs(a,n))%5 for n in range(5)]
assert 0 not in rs
print('square-block discriminant / 8 values mod 5:',rs)

# First nonzero term in G(r0) toward p=infinity, where v=1/p.
r0=c*p**3+c*p*p+(c+c*c/2)*p+c+c*c-2
G=r0+2-c*p**4/(p-1)-(r0*r0/2-s.Rational(7,4))/(p**5-1)
ser=s.series(G.subs(p,1/v),v,0,2).removeO()
assert s.expand(ser+v*(c+3*c*c/2+c**3/2))==0
print('fourth-power asymptotic error sign:',s.factor(ser.coeff(v,1)))
