"""Exact proximity test for c=2 (and general c): necessary condition  r^c (1-f) < r  with f=r-rho, 1-f=Z/al.
Compute exactly m := al*r - be = al*(1-f) ... use integer: al*r - be = al - Z.
Condition for solution c: r^c (al - Z) < r*al + ... we test necessary r^{c-1} (al - Z) < al  (since RHS<r*al ...).
Simpler exact necessary: r^{c-1}*(al-Z) < al + 6D(r-1)  (derived: r^c(1-f) = r - f - 6D(r-1)/al <= r).
"""
import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S,E
for b in [1,4,9]:
  A,s,D=A_of(b); T=s//D
  p=next_prime(T+1); best={}
  while p<=T+3_000_000:
    for a in [2,3,4,6,10,20,40]:
      Ea=E(D,s,p,a); al=D*Ea; be=s*D*S(p,a)
      r=be//al+1; Z=be-al*(r-1)       # Z = al - (al*r - be)
      # necessary for given c: r^(c-1) * Z < al + 6D(r-1)
      for c in [2,3]:
        lhs=r**(c-1)*Z; rhs=al+6*D*(r-1)
        # ratio lhs/rhs in bits
        from math import log2
        lr=(lhs.bit_length()-rhs.bit_length())+log2(float(lhs>>(lhs.bit_length()-53)))-log2(float(rhs>>(rhs.bit_length()-53)))
        key=c
        if key not in best or lr<best[key][0]: best[key]=(lr,int(p),a)
    p=next_prime(p)
  for c,v in best.items():
    print(b,'c=',c,'min log2(lhs/rhs) = %.1f'%v[0],'at p,a=',v[1:])
