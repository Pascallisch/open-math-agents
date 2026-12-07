from fractions import Fraction
from sympy import factorint,divisor_sigma,divisor_count
N=342225
assert all(2*(N//r)>divisor_sigma(N//r) for r in factorint(N))
for p in (3,13):
 a=int(factorint(N)[p]);M=N//p**a
 blocks=[]
 for r,b in factorint(M).items():
  S=sum(r**j for j in range(b+1));d=sum(j*r**j for j in range(1,b+1))
  blocks.append((Fraction(1)-Fraction(b*S,d),int(r),int(b),int(S)))
 blocks.sort()
 alpha=p;beta=2*(p-1);R=1;cross=[]
 for slope,r,b,S in blocks:
  R*=r**b;cross.append((slope,r,b,S))
  if p*divisor_sigma(R)>2*(p-1)*R:break
 assert p*divisor_sigma(R)>2*(p-1)*R
 remain=cross[:];nprod=1
 while remain:
  z=alpha+1;prod_real=prod_ref=1;jump=None
  for i,(_,r,b,S) in enumerate(remain):
   prod_real*=S;prod_ref*=sum(z**j for j in range(b+1));z=z**(b+1)
   if prod_real<prod_ref:jump=i+1;break
  assert jump is not None
  alpha0=alpha;beta0=beta;power=1
  for _,r,b,S in remain[:jump]:
   alpha*=S;beta*=r**b;power*=b+1
  assert alpha+1<=(alpha0+1)**power
  remain=remain[jump:];nprod*=power
  if remain:assert alpha<beta
 assert alpha==p*divisor_sigma(R) and p**a<alpha<(p+1)**nprod
 assert nprod==divisor_count(R) and nprod<=divisor_count(M)
 print('p,a,M:',p,a,M,'sorted crossing blocks:',[(r,b,str(v)) for v,r,b,S in cross])
 print('crossing R,tau, p^a, p sigmaR:',R,nprod,p**a,alpha)
print('heterogeneous-height reference-prefix and actual crossing controls pass')
N=945;p=3;M=35;a=3
assert N==p**a*M and all(2*(N//r)>divisor_sigma(N//r) for r in factorint(N))
assert a==divisor_count(M)-1
assert p*divisor_sigma(M)==144>p**divisor_count(M)==81
D=3*int(divisor_sigma(M))-4*M
assert D==4 and p**a*D<p*int(divisor_sigma(M))
print('p=3 sharp actual control N,M,a,tau,crossing numerator,denominator:',N,M,a,divisor_count(M),144,D)
