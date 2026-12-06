"""Verify both exact resultants symbolically and on a genuine mixed control."""
import sympy as s
d,h,E,l,p=s.symbols('d h E l p')
B=h*p+d+h
A=d*p**3-h*p**2-h*p-(d+h+E)
R=d*(d+h)**3+h*h*(d+h)**2+E*h**3
assert s.expand(h**3*A.subs(p,-(d+h)/h)+R)==0
C=h**3+(3*d+E)*h*h+(4*d*d-l)*h+2*d**3-d*l
R2=d**8-(3*d+E)*d**5*l+4*d**4*l*l-3*d*d*l**3+l**4
assert s.expand(l**3*C.subs(h,-d**3/l)+d*R2)==0
x,z,e=s.symbols('x z e')
F=x**4+(3+e)*x**3+4*x*x+3*x+1
G=z**4-3*z**3+4*z*z-(3+e)*z+1
assert s.expand(z**4*F.subs(x,-1/z)-G)==0

H,S,delta,P,Q,ex=15,24,6,7,11,246
hh=P*delta-2*H
cc=P*S-hh*Q
j=delta**2*P-hh*(cc+2*delta)-delta**2
ell=delta**2-j
a={d:delta,h:hh,p:P,E:ex,l:ell}
assert j*P==(delta+hh)*(cc-hh)-hh*ex
assert Q*B.subs(a)==A.subs(a)
assert (delta**3+ell*hh)*P==C.subs(a)
assert R.subs(a)==B.subs(a)*(delta**3+ell*hh)
assert (-delta*R2.subs(a))%(delta**3+ell*hh)==0
print('Both symbolic resultants and reciprocity verified; exact control:',H,P,Q,ex,hh,ell)
