"""Exact coefficient checks for the asymptotic inverse and the explicit square case."""
from math import comb
import sympy as s
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_gcdex,gf_mul,gf_pow_mod,gf_rem
x,t=s.symbols('x t')
for e in (2,4,6,8,12):
    n=e+1
    M=x**n+(x+1)**n
    L=(x*(x+1))**e
    A=s.rem(-x*(x+1)*s.invert(L,M,x),M,x)
    a=s.Poly(A,x).coeff_monomial(x**e)
    assert a==4*comb(3*e-3,e-2)
    print('rational inverse degree',e,'leading coefficient',a)

# No analytic interpolation: do the two polynomial operations in finite fields.
for e,p in ((24,101),(64,211),(312,1009),(312,1013)):
    n=e+1
    M=[comb(n,j)%p for j in range(n,-1,-1)]
    M[0]=2
    L=gf_pow_mod([1,1,0],e,M,p,ZZ)
    inv,_,g=gf_gcdex(L,M,p,ZZ)
    assert g==[1]
    A=gf_rem(gf_mul([p-1,p-1,0],inv,p,ZZ),M,p,ZZ)
    assert len(A)==e+1 and A[0]==4*comb(3*e-3,e-2)%p
    print('finite-field inverse degree',e,'prime',p,'leading coefficient',A[0])

r=x+t
M=x**3+r**3-1
L=x**2*r**2
K=(x-1)*(r-1)
F=(x*x+x+1)*(r*r+r+1)
D=(t**4+t**2+1)**2
P=4*(t**4-3*t**2-1)*x**2+2*(2*t**5+t**4-6*t**3+3*t**2-2*t-1)*x+(t-1)*(5*t**5+6*t**4-5*t**3-2*t**2-3*t-4)
Q=2*(t**4-3*t**2-1)*x**3+(3*t**5+t**4-9*t**3+3*t**2-3*t-1)*x**2+(t+1)*(t+2)*(t**2-t+1)**2*x-(t**2-t+1)**2*(t**2+t+1)
assert s.expand(L*P+K*D-M*Q)==0
W,R=s.div(x*r*Q-P,K,x);assert s.expand(R)==0 and s.Poly(W,x,t).domain==ZZ
assert s.expand(L*W-F*Q-D)==0
print('exact bivariate square-pair identities, integral quotients, and determinant all checked')

# Check the doubled exact inversion with both parities and both signs.
for U in (1,9,15,945):
    q,gap=71,2
    sig=sum(i for i in range(1,U+1) if U%i==0)
    sub={x:q,t:gap}
    f,l,k,Mq,d,pv,Qv,Wv=(int(Y.subs(sub)) for Y in (F,L,K,M,D,P,Q,W))
    C=U*l; delta=2*C-f*sig
    h=q*(q+gap)*sig-2*U*k
    J,rem=divmod(d*h-delta*pv,Mq); assert rem==0
    assert 2*d*U==J*f+delta*Wv and d*sig==J*l+delta*Qv
    print('doubled integer check',U,'signed deficit',delta,'parity',delta%2)
