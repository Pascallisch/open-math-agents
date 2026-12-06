from fractions import Fraction as Q
from itertools import combinations
from math import prod,isqrt
pr=lambda n:n>1 and all(n%d for d in range(2,isqrt(n)+1))
primes=[n for n in range(5,40) if pr(n)]
S=lambda pp:prod((Q(p,p-1) for p in pp),start=Q(1))
for p in (7,13,19,31,37):
 allowed=[v for v in primes if v!=p and (p*p+p+1)%v]
 L=2-Q(2,p); cand=[z for z in combinations(allowed,6) if S(z)>L]
 print('p',p,'supports',cand)
 if p not in (13,19,31):continue
 U=Q(2*p*p,p*p+p+1)
 for row in cand:
  def I(floors):return prod((Q(t**(floors.get(t,2)+1)-1,t**floors.get(t,2)/(t-1)) for t in row), start=Q(1))
  # exact geometric ratio
  def J(d):return prod((Q(t**(d.get(t,2)+1)-1,(t-1)*t**d.get(t,2)) for t in row),start=Q(1))
  if row[-1]==23: print(row,'min-U', J({})-U)
  if row[-1]==29: print(row,'forced-U',J({7:4,11:6})-U)
  if row[-1]==31: print(row,'forced-U',J({5:6})-U)
  if row[-1]==37:
   print(row,'5>=6 forced-U',J({5:6,7:4,11:6})-U)
   print(row,'5=2 saturation - L', Q(31,25)*S([v for v in row if v!=5])-L)
