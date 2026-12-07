from math import gcd,isqrt,prod

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(r**e for r,e in marks);S=prod(sum(r**i for i in range(e+1)) for r,e in marks)
s=345874484812231;p=2571094601391230315899098709;q=2571094601391230315899096481
pock(s,(9857,3222151));pock(p,(5150763264407,41597307515537));pock(q,(4400309,1824090033377))
assert len({p,q,s})==3 and all(v>942 and H%v for v in (p,q,s))
A=104*S*(s+1);B=105*H*s;d=B-A
assert d>0 and gcd(H*s,S*(s+1))==gcd(S*(s+1),105*157)==1
assert p>A//d and p%3==1 and q%3==2 and (p*p*q)%13 in (3,10)
C=A*sum(p**i for i in range(5));h=B*p**4-C
assert h>0
Delta=C*C+4*h*(C-157);z=isqrt(Delta)
assert z*z<Delta<(z+1)*(z+1)
root=(C+z)//(2*h)
f=lambda x:h*x*x-C*(x+1)+157
while f(root)>0:root-=1
while f(root+1)<=0:root+=1
assert f(root)<=0<f(root+1) and q<root
Q=H*s*p**4*q*q;sig=S*(s+1)*sum(p**i for i in range(5))*(q*q+q+1)
assert gcd(Q,sig)==gcd(sig,105*157)==1
F=104*sig-105*Q-157; E=624*sig-630*Q
assert F==-f(q)>0 and E==942+6*F
print('terminal_s=',s,'p_floor_bound=',A//d,'s_prefix_gcds=1,1')
print('p=',p,'q=',q,'qroot_floor=',root,'p_minus_q=',p-q)
print('prime_certificates=all witness=2 discriminant_nonsquare=True')
print('Q_gcd_sigmaQ=',gcd(Q,sig),'output_filter_gcd=',gcd(sig,105*157),'N_gcd_sigmaN=',gcd(315*Q,624*sig))
print('F=',F)
print('actual_E=',E)
# Exact squarefreeness certificate: the true integer discriminant modulo 7.
from sympy import Poly, symbols, gcd as poly_gcd
x=symbols('x'); P=Poly(x**4+x**3+x**2+x+1,x,modulus=7)
assert A%7==157%7==3 and B%7==0
assert poly_gcd(P,P.diff()).degree()==0
assert poly_gcd(P+Poly(1,x,modulus=7),P.diff()).degree()==0
print('discriminant_mod_7=Phi5*(Phi5+1) squarefree=True degree=8 genus=3')
