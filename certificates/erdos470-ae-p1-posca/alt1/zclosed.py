"""Closed form for the ALT1 candidate r and Z.  Exact.
Let S=sigma(p^{a-1}), Ea=D p^a - s S.  al=D Ea, be=s Ea + 2As S.
Claim: (p-1) be = s (D p^a (p-1) + (2A-s)(p^a-1)) = s(D p^{a+1} - D p^a + D p^a - D) = s D (p^{a+1}-1)
  since 2A-s=D.  Hence be = s D (p^{a+1}-1)/(p-1) = s D sigma(p^a)   (independent of ... check)
  and be/al = s sigma(p^a)/Ea.
"""
import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S,E
for b in [1,4,9]:
  A,s,D=A_of(b); T=s//D; p=next_prime(T)
  for k in range(3):
    for a in [2,3,7]:
      Ea=E(D,s,p,a); al=D*Ea; be=s*Ea+2*A*s*S(p,a-1)
      assert be == s*D*S(p,a), (b,int(p),a)
      # Z = be mod al
    p=next_prime(p)
print('be = s*D*sigma(p^a) exact on all tested (b,p,a)')
