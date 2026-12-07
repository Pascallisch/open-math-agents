from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from sympy import isprime, divisors
prime=[p for p in range(3,100,2) if isprime(p)]
tests=late=low=0
for a in range(3,60,2):
 for D in range(1,a):
  for tail in [*((p,) for p in prime),*combinations(prime[:11],2),*combinations(prime[:5],3)]:
   k,p=len(tail),tail[0]
   if 2*a>= (2*a-D)*prod(F(t,t-1) for t in tail):continue
   for f in range(1,7):
    if f*p<=a-D-2*f+1:continue
    tests+=1
    assert F(D,2*a)<1-prod(1-F(1,p+2*j) for j in range(k))
    assert (D-2*k*f)*p<2*k*(D+2*f-1)
    if p>=4*k*(k+1)*f:
     late+=1
     assert D<=2*k*f
     if k==1:
      for u in range(1,5):
       sig=(p**(u+1)-1)//(p-1)
       e=(2*a-D)*sig-2*a*p**u
       if 0<e<f:
        low+=1
        assert u==1 and p*D==2*a-D-e
X=315*107*3761;p=828523;N=X*p;h=3;f=3761
W=(1,3,7,9,21,35,63,105,107,315)
assert all(isprime(r) for r in (107,3761,p)) and 624*107*3761>630*106*3760
core_sums={0}
for d in divisors(315)[:-1]:core_sums|={x+d for x in core_sums}
assert set(range(0,312,3))<=core_sums
a=X//h; S=(sum(divisors(X))-X)//h;D=a-S
assert (D,(S-2*f+1)//f)==(102,11232) and p>=8*f
assert len(set(W))==len(W) and all(N%d==0 for d in W)
assert sum(W)==sum(divisors(N))-2*N==666
assert all(2*(N//r)>sum(divisors(N//r)) for r in (3,5,7,107,3761,p))
print(tests,late,low,'abstract fold, large-prime fold, one-prime low-excess controls; strict actual witness verified')
