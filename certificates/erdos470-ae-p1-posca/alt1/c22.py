"""(a,c)=(2,2): Lemma R form2  E_2(p) σ(r^2) - 2A p^2 σ(r) = 6  is symmetric in p<->r and of bidegree (2,2):
   F(p,r) = (Dp^2 - s p - s)(r^2+r+1) - 2A p^2 (r+1) - 6 = 0.
As a quadratic in r: coefficients E2(p), -s σ(p^2), -s σ(p^2) - 6  ->  discriminant
   Q(p) = s^2 σ(p^2)^2 + 4 E2(p) (s σ(p^2) + 6),  and  y := 2 E2(p) r - s σ(p^2)  satisfies y^2 = Q(p).
Check symbolically; Q quartic with leading coefficient s(s+4D) = s(8A-3s).
Runge test: if s(s+4D) is a perfect square then integer points are effectively bounded. Test b <= 400 exactly.
Also general (a,c): genus/Runge leading coefficients for quadratic-in-r only when c=2."""
import sys; sys.path.insert(0,'../p27')
import sympy as sp
from gmpy2 import mpz, is_square, isqrt
from core1 import A_of
A,D,p,r=sp.symbols('A D p r'); s=2*A-D
E2=D*p**2-s*(p+1); F=E2*(r**2+r+1)-2*A*p**2*(r+1)-6
Fsym=F.subs({p:r,r:p},simultaneous=True)
orig=sp.expand(2*A*p**2*r**2 - s*(p**2+p+1)*(r**2+r+1) - 6)
print('F == deficiency(P)-6 :', sp.expand(F-orig)==0, '; symmetric:', sp.expand(F-Fsym)==0)
Q=sp.expand(s**2*(p**2+p+1)**2 + 4*E2*(s*(p**2+p+1)+6))
y=2*E2*r - s*(p**2+p+1)
print('y^2 - Q == 4 E2 * F :', sp.expand(y**2-Q-4*E2*F)==0)
print('lc(Q) =', sp.factor(sp.Poly(Q,p).LC()))
sq=[]; 
for b in range(1,401):
    A0,s0,D0=A_of(b); lc=s0*(s0+4*D0)
    if is_square(lc): sq.append(b)
print('b<=400 with s(s+4D) a perfect square (Runge applies):', sq)
