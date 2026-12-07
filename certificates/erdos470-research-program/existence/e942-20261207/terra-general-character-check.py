"""Integer identity and local non-equality control for director's even-g characters."""
from math import gcd,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for g in range(6,1001,2):
 I=(g-3)*(g+1);O=g*(g-4);T=g*g-3*g-2
 assert I==(g-1)**2-4 and O==(g-2)**2-4
 assert (g-2)**2<I<(g-1)**2
 assert (g-3)**2<O<(g-2)**2
 assert I*O==T*T-4 and (T-1)**2<I*O<T*T
 assert 15%gcd(I,O)==0
 for p in (2*g+1,2*g+3):
  H=p*p+(1-g)*p+1;U=p*p-g*p+g
  assert gcd(H,U)==1
  assert (p-1)**2-(g-3)*p==H
  assert (p+1)**2-(g+1)*p==H
  assert (p-g)**2+g*H==(g+1)*U
  assert (p-g+2)**2-(4-g)*H==(g-3)*U
# Actual polynomial support control only: sigma equation deliberately fails.
g=6;p=281;q=77557;H=p*p-5*p+1;U=p*p-6*p+6
assert H==q and prime(q) and U==109*709 and prime(109) and prime(709)
for ell in (109,709):
 assert pow(3,(ell-1)//2,ell)==1
 assert pow((-6*q)%ell,(ell-1)//2,ell)==1
assert q+1!=2*U
print('even g=6..1000: four exact polynomial identities, nonsquare intervals, gcd|15')
print('g=6,p=281: H=77557, U=109*709; both output characters split')
print('actual sigma(H)=77558 differs from required 154562; not a solution')
