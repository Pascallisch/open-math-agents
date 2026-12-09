import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S,E
from fractions import Fraction as Fr
import statistics
for b in [1,4,9]:
  A,s,D=A_of(b); T=s//D; p=next_prime(T)
  res={}
  while p<=T+3_000_000:
    L=D*p-2*A
    for a in [2,3,4,6]:
      Ea=E(D,s,p,a); al=D*Ea; be=s*D*S(p,a)
      r=be//al+1; Z=be-al*(r-1)
      eps=Fr(2*int(A)*int(s),int(L)*int(Ea))
      assert eps>0
      x=Fr(int(p*s),int(L)); fl=x.numerator//x.denominator; fr=x-fl
      # rho = x - eps
      rho=x-eps; fl2=rho.numerator//rho.denominator
      assert r-1==fl2
      zr=rho-fl2
      assert Fr(int(Z),int(al))==zr
      res.setdefault(a,[]).append((float(Fr(int(Z),int(al))), float(eps)))
    p=next_prime(p)
  for a,v in res.items():
    zs=[t[0] for t in v]
    print(b,a,'n=',len(v),'Z/al min %.3g max %.3g median %.3f'%(min(zs),max(zs),statistics.median(zs)),
      ' Z/al<1e-3:',sum(z<1e-3 for z in zs),' Z/al>0.999:',sum(z>0.999 for z in zs), ' frac(eps>=frac):', sum(not t[1] for t in v))
