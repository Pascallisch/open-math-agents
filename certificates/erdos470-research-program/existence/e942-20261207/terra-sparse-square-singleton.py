from fractions import Fraction
from math import gcd,prod
blocks=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)]
H=prod(p**e for p,e in blocks);SH=prod(sum(p**j for j in range(e+1)) for p,e in blocks)
x=88494327859513;V=H//x;SV=SH//(x+1);U=100088415978312721
D=2*V*(x-1)-SV*x
T1=Fraction(2*V*(x-1)*x,D*x+SV);T2=Fraction(2*V*(x-1)*x*x,D*x*x+SV);Ti=Fraction(2*V*(x-1),D)
floor=lambda q:q.numerator//q.denominator
assert D>0 and T1<T2<Ti<U and floor(T1)%25==0 and floor(T2)==floor(Ti)==U-1 and (U-1)%2==0
assert all(Fraction(1,2)<z-floor(z)<Fraction(3,5) for z in (T1,T2,Ti))
# Convex joint upper bound: endpoints are dominated by 5/2*(U+2)^3;
# that value times U is strictly less than 3U^4.
assert 5*(U+2)**3>2*(8*U*U+4*U)
assert 5*(U+2)**3<6*U**3
Lmax=3*U**4
G9=sum(x**j for j in range(10))
for E,C in ((630,1301721088135499248168894707573075963022345323158603359554877),(942,2249424617436771153719537989596098186945696309716766135217665)):
 assert G9>2*V*Lmax+x*E
 P=SH//6;assert gcd(C,P)==1
 for b in range(2,9):
  Hb=V*x**b;sig=SV*sum(x**j for j in range(b+1));g=gcd(2*Hb,sig)
  if E%g:continue
  mod=sig//g;least=(-E//g*pow(2*Hb//g,-1,mod))%mod
  assert least>=Lmax
  print('E',E,'b',b,'least_exceeds_bound=True')
 kmax=(Lmax-1-C)//P
 assert kmax==123000885
 classes=[a for a in range(105) if gcd(C+a*P,105)==1]
 count=sum((kmax-a)//105+1 for a in classes if a<=kmax)
 assert len(classes)==48 and count==({630:56228977,942:56228976}[E])
 print('E',E,'b_ge9_excluded=True','k_range=0..',kmax,'k_after_mod105=',count)
# Small algebra control for both exact output-divisor identities.
H0=45;SH0=78;r=7;s=11;E=SH0*(r*r+r+1)*(s+1)-2*H0*r*r*s
assert E>0 and (2*H0*s+r*E)%(r*r+r+1)==0 and (2*H0*r*r-E)%(s+1)==0
print('toy H=45 r=7 s=11 actual_E=',E,'output_identities=True')
# Director's unrun hybrid split: verify cut and monotone-polynomial constants only.
P=SH//6
caps=(8*U**4-1)//10000
for E,C in ((630,1301721088135499248168894707573075963022345323158603359554877),(942,2249424617436771153719537989596098186945696309716766135217665)):
 assert C>16*U**3+4*U**2
 km=(caps-C)//P;assert km==32799
 assert (2*H*C+E)%SH==0 and (2*H*P)%SH==0
 print('hybrid E',E,'far_k_max',km,'monotone_constant=True','near_width=10000')
J=SH0*(r*r+r+1)*(s+1)//SH0
L=r*r*s
poly=r**4+r**3+(1-(J-L))*r*r+L*r+L
assert poly==0
print('toy_quartic_zero=True; no hybrid arm enumerated')
