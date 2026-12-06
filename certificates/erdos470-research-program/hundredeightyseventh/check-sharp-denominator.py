"""Check normalized denominator construction on ordinary-sized integer controls."""
import sympy as s
from sympy.polys.domains import ZZ
x=s.symbols('x')
for e in (2,4,6,8):
    for t in (2,4,10):
        u=x+t; Fx=sum(x**i for i in range(e+1)); Fu=sum(u**i for i in range(e+1))
        M=x**(e+1)+u**(e+1)-1; L=(x*u)**e; K=(x-1)*(u-1)
        sx=Fx.subs(x,-t); su=Fu.subs(x,0)
        Qx,r=s.div(Fx-sx,u,x); assert r==0
        Qu,r=s.div(Fu-su,x,x); assert r==0
        Vx,r=s.div(s.expand(u*sx**e-M*Qx**e),Fx,x); assert r==0
        Vu,r=s.div(s.expand(x*su**e-M*Qu**e),Fu,x); assert r==0
        N=-Vx*Vu; B=2*e*e-3*e+2
        R=s.rem(2**B*N,M,x); D=2**B*(sx*su)**e
        assert s.Poly(R,x).domain==ZZ and s.Poly(Vx,x).degree()<=e*e-e+1
        Z,r=s.div(s.expand(L*R+K*D),M,x); assert r==0 and s.Poly(Z,x).domain==ZZ
        print('e',e,'gap',t,'integral inverse coefficients and Bezout quotient')
