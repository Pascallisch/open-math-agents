from sympy import primerange,n_order,isprime,divisor_sigma
from fractions import Fraction as F
assert int(divisor_sigma(3**13))==4*547*1093 and isprime(547) and isprime(1093)
candidates=[]
for p in primerange(5,354):
 orders=[int(n_order(p,l)) for l in (547,1093)]
 for d in sorted(set(q for q in orders if q%2 and isprime(q))):
  v=sum(p**i for i in range(d));z=v
  for ell in (547,1093):
   while z%ell==0:z//=ell
  assert z>1
  candidates.append((p,d,z,orders))
print('order candidates',candidates)
assert [r[0] for r in candidates]==[11,151,271,293,353]
T=F(1094,1093)*(F(1,546)+F(1,1092)+F(1,546*1092))
U=F(3,2)*F(21,17)*F(353,352)**2/(1-T)
assert U<2
print('non-Mersenne reciprocal bound',float(T),'index upper',float(U))
