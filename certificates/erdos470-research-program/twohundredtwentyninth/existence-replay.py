from fractions import Fraction as F
from math import prod
from sympy import primerange,factorint

def sat(P):return prod((F(p,p-1) for p in P),start=F(1))
def ix(fs):return prod((F(sum(p**i for i in range(e+1)),p**e) for p,e in fs.items()),start=F(1))
# Basic five-base bound and finite rank-six p cap.
for p in (7,13,19):
 smallest=[q for q in primerange(5,50) if q!=p][:5]
 assert sat(smallest)<F(2*p-2,p)
assert 2/(2-sat([5,7,11,13,17,19]))<40
# p=7: 19 divides supplier repunit and is forbidden as an input.
assert (7**2+7+1)%19==0
assert sat([5,11,13,17,23,29])<F(12,7)
# p=37: 7 divides supplier repunit and is forbidden.
assert (37**2+37+1)%7==0
assert sat([5,11,13,17,19,23])<F(72,37)
# p=31: six smallest bases all forced; input-output collisions increase floors.
assert sat([5,7,11,13,17,23])<F(60,31)
assert ix({5:6,7:4,11:6,13:2,17:2,19:2})>F(1922,993)
# For p=13 and 19, confirm the forced five support and bound on sixth.
for p in (13,19):
 S=[5,7,11,17,19] if p==13 else [5,7,11,13,17]
 pool=[q for q in primerange(5,150) if q!=p and q!=61 and q!=127]
 for miss in S:assert sat([q for q in pool if q!=miss][:6])<F(2*p-2,p)
 A=sat(S);cap=F(2*p-2,p)/(F(2*p-2,p)-A)
 assert cap<F(40)
 for r in (23,29,31,37):
  e5=6 if r==31 else 2
  f={5:e5,7:4,11:6,**({17:2,19:2} if p==13 else {13:2,17:2}),r:2}
  if r in (23,29) and p==19:f[r]=4
  if r==37:
   allS=S+[r]
   assert sat(allS)*F(31,25)/F(5,4)<F(2*p-2,p)
   f[5]=6
  bound=F(2*p*p,p*p+p+1)
  assert ix(f)>bound
  print('excluded',p,r,'floor',ix(f),'upper',bound)
# Verify the collision divisibility claims directly.
for p,e,ell in [(5,2,31),(5,4,11),(7,2,19),(11,2,7),(11,2,19),(11,4,5),(23,2,7),(29,2,13)]:
 assert sum(p**i for i in range(e+1))%ell==0
print('all rational comparisons and collisions verified')
