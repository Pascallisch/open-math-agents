"""Lemma R (general d, general c>=1):  with al = D*Ea, be = s*D*sigma(p^a), Z = be - al(r-1):
   sigma(P) = 2P - d  <=>  Z * sigma(r^{c-1}) = al - d*D  <=>  Ea*sigma(r^c) - 2A p^a sigma(r^{c-1}) = d.
Consequence: if a solution has Ea > d then Z >= 1, and c is pinned by (r-1) | (al - dD)  (since (r-1) | sigma(r^{c-1})(r-1) = r^c-1 ... )
   and Z = (al-dD)/sigma(r^{c-1}) must equal be - al(r-1)  ( = be mod al ).
Planted controls: random generic d>0 instances that are solutions by construction; check both forms hold, and the solver recovers them."""
import sys, random; sys.path.insert(0,'../p27')
from gmpy2 import mpz
from core1 import A_of
from alt1 import S,E,roots_c
import sympy as sp
# symbolic
A,D,p,r,d=sp.symbols('A D p r d', positive=True); a,c=sp.symbols('a c', integer=True, positive=True)
s=2*A-D
Sa=(p**(a+1)-1)/(p-1); Sam1=(p**a-1)/(p-1); Sc=(r**(c+1)-1)/(r-1); Scm1=(r**c-1)/(r-1)
Ea=D*p**a - s*Sam1; Ec=D*r**c - s*Scm1
orig=Ea*Ec - d*D - 2*A*s*Sam1*Scm1
new=Ea*Sc - 2*A*p**a*Scm1 - d
print('symbolic ratio new/orig =', sp.factor(sp.simplify(new/orig)))
al=D*Ea; be=s*Ea+2*A*s*Sam1
Z=be-al*(r-1)
R=Z*Scm1-(al-d*D)
print('symbolic ratio R/orig =', sp.factor(sp.simplify(R/orig)))
# planted numeric controls with physical cores
random.seed(470); n=0; ok1=0; ok2=0; rec=0
for b in [1,4,9]:
  A0,s0,D0=A_of(b)
  for _ in range(150):
    p0=mpz(random.choice([101,103,107,109,113,127,131]))
    r0=mpz(random.choice([137,139,149,151,157,163]))
    a0=random.randint(2,5); c0=random.randint(2,5)
    dd=2*A0*p0**a0*r0**c0 - s0*S(p0,a0)*S(r0,c0)
    if dd<=0: continue
    n+=1
    Ea0=E(D0,s0,p0,a0); al0=D0*Ea0; be0=s0*Ea0+2*A0*s0*S(p0,a0-1)
    Z0=be0-al0*(r0-1)
    ok1+= (Z0*S(r0,c0-1) == al0-dd*D0)
    ok2+= (Ea0*S(r0,c0) - 2*A0*p0**a0*S(r0,c0-1) == dd)
    h,_,_=roots_c(A0,s0,D0,p0,a0,d=dd)
    rec+= any(x['r']==r0 and x['c']==c0 for x in h)
print('planted generic-d solution controls:',n,' Lemma R form1 ok',ok1,' form2 ok',ok2,' solver recovered',rec)
