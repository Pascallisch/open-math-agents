"""Lemma S (exact).  Notation: L = Dp - 2A, sig_a = sigma(p^a), Ea = D p^a - s sigma(p^{a-1}), r = candidate prime with exponent c,
m = Z/D = s*sig_a - Ea*(r-1) (integer), k = p*s - L*(r-1) (integer), u_c = sigma(r^{c-1}).
 (S1) p*Ea - L*sig_a = 2A                                   (all p, a)
 (S2) L*m + 2A*s = Ea*k                                     (all p, a, r)
 (R)  sigma(A p^a r^c) = 2 A p^a r^c - d  <=>  m*u_c = Ea - d            (Lemma R / D)
 (S3) Ea*j_c - (2As*u_c - dL) = L*(m*u_c - (Ea-d)); so under (R):  Ea * j_c = 2As*u_c - d*L,   j_c := k*u_c - L
Symbolic proof via sympy + planted generic-d controls + hand control (A=s=D=1,p=3,a=2,r=5,c=2,d=47)."""
import sys, random; sys.path.insert(0,'../p27')
import sympy as sp
from gmpy2 import mpz, next_prime
from alt1 import S,E
from core1 import A_of
A,D,p,r,d=sp.symbols('A D p r d'); a,c=sp.symbols('a c',integer=True,positive=True)
s=2*A-D; Pa=sp.symbols('Pa'); Rc=sp.symbols('Rc')   # Pa=p^a, Rc=r^c
sig_a=(p*Pa-1)/(p-1); sig_am1=(Pa-1)/(p-1); u=(Rc-1)/(r-1)
Ea=D*Pa - s*sig_am1; L=D*p-2*A
m=s*sig_a - Ea*(r-1); k=p*s - L*(r-1)
print('S1:', sp.simplify(p*Ea - L*sig_a - 2*A)==0)
print('S2:', sp.simplify(L*m + 2*A*s - Ea*k)==0)
# S3: E_a j - (2As u - dL) = -L*(m u - (Ea - d)) identically?
j=k*u-L
print('S3 (Ea*j-(2As*u-dL)) == L*(m*u-(Ea-d)) :', sp.simplify(Ea*j-(2*A*s*u-d*L) - L*(m*u-(Ea-d)))==0)
# R vs deficiency: m*u - (Ea-d) == -(deficiency(P)-d)  (Lemma R/D form)
Sc=(r*Rc-1)/(r-1)
defP=2*A*Pa*Rc - s*sig_a*Sc
print('R :', sp.simplify((m*u-(Ea-d)) + (defP-d))==0)
# hand control
A0,s0,D0,p0,a0,r0,c0,d0=1,1,1,3,2,5,2,47
Ea0=E(D0,s0,p0,a0); L0=D0*p0-2*A0; m0=s0*S(p0,a0)-Ea0*(r0-1); k0=p0*s0-L0*(r0-1); u0=S(r0,c0-1); j0=k0*u0-L0
print('hand:', 2*A0*p0**a0*r0**c0 - s0*S(p0,a0)*S(r0,c0)==d0, m0*u0==Ea0-d0, Ea0*j0==2*A0*s0*u0-d0*L0, (Ea0,j0))
# planted generic-d (as ctlR): p,r ~ 2s/D
random.seed(4702); n=ok=0
for _ in range(300):
    A1=mpz(random.randrange(10**30,10**31))|1; D1=A1//random.randint(10**5,10**7); s1=2*A1-D1; T=s1//D1
    p1=next_prime(2*T+random.randint(2,T//8)); r1=next_prime(2*T+random.randint(2,T//4))
    if p1==r1: continue
    a1,c1=random.randint(2,6),random.randint(2,6)
    d1=2*A1*p1**a1*r1**c1 - s1*S(p1,a1)*S(r1,c1)
    if d1<=0: continue
    Ea1=E(D1,s1,p1,a1); L1=D1*p1-2*A1; m1=s1*S(p1,a1)-Ea1*(r1-1); k1=p1*s1-L1*(r1-1); u1=S(r1,c1-1); j1=k1*u1-L1
    n+=1; ok+= (p1*Ea1-L1*S(p1,a1)==2*A1) and (L1*m1+2*A1*s1==Ea1*k1) and (m1*u1==Ea1-d1) and (Ea1*j1==2*A1*s1*u1-d1*L1) and not (Ea1*j1==2*A1*s1*u1-(d1+1)*L1)
A1,s1,D1=A_of(1); T=s1//D1
for _ in range(100):
    p1=next_prime(2*T+random.randint(2,T//8)); r1=next_prime(2*T+random.randint(2,T//4))
    if p1==r1: continue
    a1,c1=random.randint(2,5),random.randint(2,5)
    d1=2*A1*p1**a1*r1**c1 - s1*S(p1,a1)*S(r1,c1)
    if d1<=0: continue
    Ea1=E(D1,s1,p1,a1); L1=D1*p1-2*A1; m1=s1*S(p1,a1)-Ea1*(r1-1); k1=p1*s1-L1*(r1-1); u1=S(r1,c1-1); j1=k1*u1-L1
    n+=1; ok+= (p1*Ea1-L1*S(p1,a1)==2*A1) and (L1*m1+2*A1*s1==Ea1*k1) and (m1*u1==Ea1-d1) and (Ea1*j1==2*A1*s1*u1-d1*L1) and not (Ea1*j1==2*A1*s1*u1-(d1+1)*L1)
print('planted generic-d (incl. physical H_1):',ok,'/',n)
