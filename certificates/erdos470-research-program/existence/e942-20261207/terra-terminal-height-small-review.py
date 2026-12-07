from fractions import Fraction
from math import prod,gcd
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks);S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S;B=105*H;D=B-A
assert D>0 and A>157 and (A//D+1)%2==0
L=B//D+1;e=D*L-B
assert L==345874484812139 and e==5783931430973412785856937136514435994 and e>0
bound=Fraction(2*A*L,e)+Fraction(1,2);R=bound.numerator//bound.denominator
assert R==4198426323395916923607387600054
Knum=(A*A*(R+1)**2+157)*L+A*(R+1)
assert L**12<Knum<L**13
print('L=',L,'e=',e,'R=',R,'L^11<K<L^12=True')
# Two positive-shift toy equations, one for each m sign.
for t,r,s,a,a0,b0 in ((5,11,17,2,967,1385),(3,7,31,2,1429,2435)):
 d=b0-a0;x=t**a;C=a0*(r+1);m=(d*t-b0)*r-a0*t
 assert m==b0*r*(t-1)-C*t and m!=0
 assert a0*sum(t**j for j in range(a+1))*(r+1)*(s+1)==b0*x*r*s+157
 den=m*x+C; num=a0*(t*x-1)*(r+1)-157*(t-1)
 assert den>0 and num>0 and s*den==num
 assert x*(C*t-m*s)==C*(s+1)+157*(t-1)
 if m<0:assert x<C
 else:assert s<C*t and t**(a-1)<C*C+C+157
 print('planted_t,r,s,a=',t,r,s,a,'m=',m,'den_positive=True identities=True')
# Without t ∤ Br, the nonvanishing argument is not valid.
t,r,a0,b0=3,2,4,9
assert t!=r and b0%t==0 and ((b0-a0)*t-b0)*r-a0*t==0
print('freshness_omission_countercontrol t=3 r=2 A=4 B=9 m=0')
