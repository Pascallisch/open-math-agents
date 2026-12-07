from math import gcd,prod
from fractions import Fraction
blocks=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)]
H=prod(p**e for p,e in blocks);SH=prod(sum(p**j for j in range(e+1)) for p,e in blocks)
x=88494327859513;V=H//x;SV=SH//(x+1)
assert H==7342932460058674499064847886545578558309897230761555231105065
assert SH==14685864920117348851400778377823407739133798515858330806648832
assert H%x==SH%(x+1)==0 and SV*(x+1)==SH
Ds=2*V*(x-1)-SV*x;assert Ds>0 and SH>942
U=100088415978312721
T1=Fraction(2*V*(x-1)*x,Ds*x+SV)
T2=Fraction(2*V*(x-1)*x*x,Ds*x*x+SV)
Ti=Fraction(2*V*(x-1),Ds)
floor=lambda z:z.numerator//z.denominator
assert floor(T1)==100088415977033525 and floor(T1)%25==0
assert floor(T2)==floor(Ti)==U-1 and (U-1)%2==0
assert T1<T2<Ti<U
print('H,V,x,sigmaV=',H,V,x,SV)
print('threshold_floors=',floor(T1),floor(T2),floor(Ti),'U=',U)
for E,expected in [(630,1301721088135499248168894707573075963022345323158603359554877),(942,2249424617436771153719537989596098186945696309716766135217665)]:
 c1=None
 for b in range(1,8):
  Hb=V*x**b; G=sum(x**j for j in range(b+1));S=SV*G
  g=gcd(2*Hb,S)
  if E%g:
   print('E=',E,'b=',b,'gcd=',g,'congruence_impossible=True')
   continue
  mod=S//g;least=(-E//g*pow((2*Hb//g)%mod,-1,mod))%mod
  assert 0<=least<mod and (2*Hb*least+E)%S==0
  if b==1:
   c1=least;assert c1==expected
  else:assert least>expected
  print('E=',E,'b=',b,'gcd=',g,'least_ge_C=',least>=expected)
 G8=sum(x**j for j in range(9))
 assert c1==expected and G8>2*V*expected+x*E and 4*U**3<expected
 print('E=',E,'C=',expected,'G8_greater=True','4U3_lt_C=True')
# Generic integer identity for every b follows from (x-1)G_b=x^(b+1)-1.
for b in range(1,10):
 G=sum(x**j for j in range(b+1))
 assert (pow(x,b+1,G)-1)%G==0
print('small_b_power_identity=True; algebra proves all b')
