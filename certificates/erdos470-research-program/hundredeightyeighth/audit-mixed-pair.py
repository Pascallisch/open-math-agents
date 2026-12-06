"""Verify the mixed degree limit, monic Bezout reduction and explicit pair."""
from math import comb
import sympy as s
from sympy.polys.domains import ZZ
x,t,v=s.symbols('x t v')
for a,b in ((1,2),(1,3),(2,4),(2,6),(3,5),(4,8)):
    for eps in (1,-1):
        # Independent of root expansions: compute the inverse in a truncated ring.
        modulus=x**(b+1)
        A=s.rem(x*x*s.invert((x-eps)**(2*a),modulus,x),modulus,x)
        assert s.expand(A).coeff(x,b)==eps**b*comb(2*a+b-3,b-2)
        for gap in (2,4):
            u=x+eps*gap; M=x**(a+1)+u**(b+1)-1
            Fx=sum(x**j for j in range(a+1)); Fu=sum(u**j for j in range(b+1))
            sx=Fx.subs(x,-eps*gap); su=Fu.subs(x,0)
            Qx,rem=s.div(Fx-sx,u,x);assert rem==0
            Qu,rem=s.div(Fu-su,x,x);assert rem==0
            Vx,rem=s.div(s.expand(u*sx**b-(-1)**b*M*Qx**b),Fx,x);assert rem==0
            Vu,rem=s.div(s.expand(x*su**a-(-1)**a*M*Qu**a),Fu,x);assert rem==0
            D=sx**b*su**a
            P=s.rem(-Vx*Vu,M,x);assert s.Poly(P,x).domain==ZZ
            assert s.rem(x**a*u**b*P+D*(x-1)*(u-1),M,x)==0
    print('mixed pair',a,b,'limit coefficients and both orientation certificates')

u=x+t;M=x*x+u**3-1;L=x*u*u;K=(x-1)*(u-1);F=(x+1)*(u*u+u+1)
D=(t-1)**2*(t*t+t+1)
P=(t*t-2*t-2)*x*x+t*(2*t*t-4*t-7)*x+(t-1)*(t**3-3*t*t-6*t-1)
Q,R=s.div(s.expand(L*P+K*D),M,x);assert R==0 and s.Poly(Q,x,t).domain==ZZ
W,R=s.div(x*u*Q-P,K,x);assert R==0 and s.Poly(W,x,t).domain==ZZ
assert s.expand(L*W-F*Q-D)==0
assert s.expand(Q.subs(t,2)+2*(x+2)**2-7)==0
assert s.expand(W.subs(t,2)+2*(x+3)**2-1)==0
# Exact true integer controls, not small-excess or existence claims.
for x0,t0,U0 in ((71,2,1),(73,-2,945),(7,4,945),(11,-4,15)):
    if s.gcd(U0,x0*(x0+t0))!=1: continue
    d,p,l,f,m,k,n,w=(int(Z.subs({x:x0,t:t0})) for Z in (D,P,L,F,M,K,Q,W))
    sig=sum(j for j in range(1,U0+1) if U0%j==0)
    Delta=2*U0*l-f*sig; h=x0*(x0+t0)*sig-2*U0*k
    j,r=divmod(d*h-Delta*p,m);assert r==0
    assert 2*d*U0==j*f+Delta*w and d*sig==j*l+Delta*n
print('exact singleton/square bivariate inverse and doubled identities checked')
