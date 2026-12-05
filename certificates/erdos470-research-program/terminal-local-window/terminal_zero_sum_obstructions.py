"""Finite checks of two symbolic zero-sum obstructions; no numeric search band."""
from fractions import Fraction
from math import prod
from sympy import primerange,isprime
# Rank-two odd case: the paper reduces possible prime sets to 3 and q≤13.
# tau(M)<P is necessary; check all exponent pairs satisfying that bound.
left=[]
for P in (5,7,11,13):
 for q in (5,7,11,13):
  if q==P:continue
  for a in range(1,P):
   for b in range(1,P):
    if (a+1)*(b+1)>=P:continue
    idx=Fraction(3**(a+1)-1,2*3**a)*Fraction(q**(b+1)-1,(q-1)*q**b)
    if idx>2-Fraction(2,P):left.append((3,q,a,b,P))
assert left==[(3,5,2,1,7)]
assert 1+3+45==7*7
print('odd rank-two survivor M=45,P=7: 1+3+45=7·7')
# Geometric rows for even family 2^k p, D|2^(k+1).
checks=0;first=None
for k in range(1,7):
 B=2**(k+1)-1
 for D in (2**j for j in range(1,k+2)):
  p=B+D
  if not isprime(p):continue
  M=2**k*p;S=B*(p+1)
  for z in primerange(2,2*M//D+2):
   P=int(z)
   if M%P==0 or D*P>=2*M:continue
   candidates=[(P,0,1)] if P<=B else []
   for v in range(B+1):
    u=(-p*v)%P
    if u<=B and 0<u+p*v<=D*P:
     candidates.append((u,v,(u+p*v)//P))
   assert candidates
   checks+=1
   if first is None:first=(M,P,D,candidates[0])
print('even-family illustrative prime pairs checked:',checks,'first (M,P,D,(u,v,m)):',first)
