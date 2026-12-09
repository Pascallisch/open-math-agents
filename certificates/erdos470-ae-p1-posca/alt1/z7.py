"""Exact identity check:  L*be - p*s*al = -2AsD,  L = Dp - 2A.   Hence be/al = ps/L - 2As/(L E_a), al = D E_a.
Also: rho is strictly increasing in a (for L>0), bounded above by ps/L."""
import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S,E
n=0; bad=0
for b in [1,2,4,6,9,10,12,13,16,40]:
  A,s,D=A_of(b); T=s//D; p=next_prime(T)
  for k in range(200):
    L=D*p-2*A
    for a in range(2,41):
      Ea=E(D,s,p,a); al=D*Ea; be=s*Ea+2*A*s*S(p,a-1)
      n+=1
      if L*be - p*s*al != -2*A*s*D: bad+=1
    p=next_prime(p)
print('identity L*be - p*s*al = -2AsD : checked',n,'bad',bad)
