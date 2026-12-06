"""Exact identities on two genuine excess controls and symbolic conic checks."""
from math import isqrt
import sympy as s

def sigma(n):
    return sum(i+(n//i if i*i!=n else 0) for i in range(1,isqrt(n)+1) if n%i==0)
for H,u,v,E in ((15,7,11,126),(15,11,7,246)):
    S=sigma(H)
    d=2*H-S
    c=S*(u+v)-d*u*(v-1)
    assert c>0 and c*v*v==S*(u+1)+E*(v-1)
    assert sigma(H*u*v*v)==2*H*u*v*v+E
    assert c*(u*(v+1)+v*v+v+1)==d*u*(u+1)+E*(u+v)
    assert (d*u*(v-1)+c)//(u+v)==S
    A,B,C=c*c+4*c*d,2*c*(2*d+E-c),(c-E)**2-4*c*c
    X=2*c*v+c*u+c-E
    Y=2*A*u+B
    assert Y*Y-4*A*X*X==B*B-4*A*C
    print('exact control',H,u,v,E,'Pell residual',B*B-4*A*C)
u,v,c,d,E=s.symbols('u v c d E')
A,B,C=c*c+4*c*d,2*c*(2*d+E-c),(c-E)**2-4*c*c
F=c*(u*(v+1)+v*v+v+1)-d*u*(u+1)-E*(u+v)
X=2*c*v+c*u+c-E
assert s.expand(X**2-(A*u*u+B*u+C)-4*c*F)==0
G=8*(u*(v+1)+v*v+v+1)-16*u*(u+1)-6*(u+v)
assert s.expand(G.subs(v,u+2)-(36*u+44))==0
print('Symbolic conic transform and strict low-deficiency comparison check.')
