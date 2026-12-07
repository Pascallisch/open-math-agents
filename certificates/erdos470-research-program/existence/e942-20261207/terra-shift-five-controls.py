"""Planted exact-shift controls for the independent five-base box predicates."""
from math import gcd,prod
P=(967,991,997,1009,1021)
M=947**5
cases=((1,1,1,1,1),(1,2,3,4,7),(7,7,7,7,7),(4,3,2,1,5))
for es in cases:
 U=prod(p**e for p,e in zip(P,es))
 S=prod(sum(p**i for i in range(e+1)) for p,e in zip(P,es))
 assert gcd(U,S)==1
 B=(-pow(S,-1,U))%U
 C=(B*S+1)//U
 assert C*U-B*S==1
 for depth in range(6):
  ln=ld=hn=hd=1
  for i,(p,e) in enumerate(zip(P,es)):
   if i<depth:
    a=min(e,5);z=p**a;sig=sum(p**j for j in range(a+1))
    ln*=sig;ld*=z
    if e>=5:hn*=p;hd*=p-1
    else:hn*=sig;hd*=z
   else:
    ln*=p+1;ld*=p;hn*=p;hd*=p-1
  assert B*ln<C*ld
  assert B*M*hn>(C*M-1)*hd
 print('planted exponents retained:',es)
