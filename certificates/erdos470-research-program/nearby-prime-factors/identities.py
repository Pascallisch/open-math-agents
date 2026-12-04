from math import gcd
from sympy import Poly, expand, symbols

x, d, z = symbols('x d z')
n = x**2*(x+d)**2
T = (x*x+x+1)*((x+d)**2+x+d+1)
M = (d**4+d*d+1)**2
coeffs = (2*(d**4-3*d*d-1), (d+1)*(3*d**4+2*d**3-11*d*d+2*d-5),
          (d+1)*(d**5+4*d**4+3*d**3-12*d*d+d-6),
          5*d**5+6*d**4-5*d**3-2*d*d-3*d-4)
B = sum(c*x**(3-i) for i,c in enumerate(coeffs))
q, rem = Poly(n*B-M,x).div(Poly(T,x))
assert rem.is_zero
for c, top in zip(coeffs, (2*d**4,6*d**5,6*d**6,8*d**5)):
    for f in (c,top-c):
        assert min(Poly(f.subs(d,2+z), z).all_coeffs()) >= 0
    assert c.subs(d,2)>0
for t in (1,2):
    assert all(c.subs(d,t)%3==0 for c in coeffs)
assert expand(T.diff(x).subs(x,0) - (d+1)*(d+2)) == 0
assert expand(T.diff(x).subs(x,-d) - (d-1)*(d-2)) == 0
H=2*x**3+15*x**2+36*x-21
assert expand(q.as_expr().subs(d,2)-3*H)==0
values=[]
for r in range(147):
    if gcd(r*(r+2),147)==1:
        j=int(H.subs(x,r))*pow(r*r*(r+2)**2,-1,147)%147 or 147
        values.append(j+147 if j%2 else j)
assert len(values)==len(set(values))==35 and min(values)==4 and max(values)==292
p=x
q=x+d
assert expand((p+1)*(q+1)*(p+q-1)-p*q*(p+q+3)-(d**2-1))==0
print('Bezout identity, minimality derivatives and coefficient bounds verified')
print('35 twin residues give distinct minimum phases ranging from 4 to 292')
