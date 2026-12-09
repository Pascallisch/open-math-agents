"""Sample the candidate r across the full ordering range p in (s/D, 2s/D+2), using offsets delta multiples.
Exact: candidate r = floor(be/al)+1 ; necessary for solution with exponent c on r:  r^{c-1} Z < al + 6D(r-1)."""
import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime, is_prime
from core1 import A_of
from alt1 import S,E
from math import log2
def lg(n):
    n=abs(int(n)); bl=n.bit_length(); return bl-53+log2(n>>(bl-53)) if bl>53 else log2(n)
for b in [1,4]:
  A,s,D=A_of(b); T=s//D
  for off in [2,10,10**3,10**6,10**9,10**12,10**15,10**16,5*10**16,9*10**16,10**17]:
    p=next_prime(T+off)
    row=[]
    for a in [2,3,6]:
      Ea=E(D,s,p,a); al=D*Ea; be=s*D*S(p,a)
      r=be//al+1; Z=be-al*(r-1)
      m2=lg(r*Z)-lg(al+6*D*(r-1))   # c=2 margin bits; negative => possible
      row.append((a, round(lg(r)/log2(10),2), bool(is_prime(r)), round(m2,1)))
    print(b,'offset',off,'p=',int(p),'(a, log10 r, r prime, c=2 margin bits):',row)
