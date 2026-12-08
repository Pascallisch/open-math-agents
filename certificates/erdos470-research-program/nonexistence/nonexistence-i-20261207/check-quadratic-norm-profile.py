import sympy as S
p,x=S.symbols('p x'); L=p/3; d=x*p; W=L+d/6
H=S.prod(p+d+c for c in (-2,2,4))
V=S.prod(p+d+c+1 for c in (-2,2,4))
den=L*H-(L-1)*V
num=S.expand((L*H-W-L*den)*(3*d+10)-9*L*(L-1)*den)
N=S.Poly(num,p); D=S.Poly(den,p)
a=[N.coeff_monomial(p**i) for i in (3,2,1)]
b=[D.coeff_monomial(p**i) for i in (3,2,1)]
q0=S.factor(a[0]/b[0]); q1=S.factor((a[1]-q0*b[1])/b[0]); q2=S.factor((a[2]-q0*b[2]-q1*b[1])/b[0])
j=S.symbols('j'); mod=9*j*x*x+9*j*x-50
def red(v):
 n,d=S.fraction(S.cancel(v)); return S.factor(S.rem(n*S.invert(d,mod,x),mod,x))
s=red(-q1/S.diff(q0,x));print('s',s,flush=True)
u=red(-(S.diff(q0,x,2)*s*s/2+S.diff(q1,x)*s+q2)/S.diff(q0,x));print('u',u,flush=True)
c=red(9*j*(1+2*x)*s); alpha=S.expand(c).coeff(x);beta=S.expand(c).coeff(x,0);print('c',c,'alpha',alpha,'beta',beta,flush=True)
v=red(9*j*((1+2*x)*u+s*s)-alpha*s);print('v',v,flush=True)

assert S.simplify(alpha + (3609*j+450)/100)==0
assert S.simplify(beta + 30*j + S.Rational(309,2))==0
assert S.simplify(v + 3*((456273*j**2+45000*j)*x-7484850*j+257500)/500000)==0
print("exact assertions passed")
