# P20: independent exact replay of the seven-pair menu (8bfb340).
import sympy as sp
T,q,r,U,V,a,b=sp.symbols('T q r U V a b',positive=True)
d=sp.Symbol('d',positive=True)
# E(P m)/d = (T-1)sigma(m) - T m, sigma(U)=(qU-1)/(q-1), sigma(V)=(rV-1)/(r-1)
Ed=(T-1)*(q*U-1)/(q-1)*(r*V-1)/(r-1)-T*U*V
J=T*(q+r-1)-q*r
lhs=sp.simplify((q-1)*(r-1)*Ed)
rhs=J*U*V-(T-1)*(q*U+r*V-1)
print('identity ((q-1)(r-1)/d)E = JUV-(T-1)(qU+rV-1):', sp.simplify(lhs-rhs)==0)
k=q-T
print('J = T(q-1) - k r:', sp.expand(J-(T*(q-1)-k*r))==0)
# terminal formula
M,p,e,sM=sp.symbols('M p e sM',positive=True)
D=2*M-sM; L=2*M-p*D
E_term=sM*(p**(e+1)-1)/(p-1)-2*M*p**e
print('E(Mp^e)=(L p^e - sigma M)/(p-1):', sp.simplify(E_term-(L*p**e-sM)/(p-1))==0)
