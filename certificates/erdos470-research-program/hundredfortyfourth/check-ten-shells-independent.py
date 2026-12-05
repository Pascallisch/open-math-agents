from sympy import divisors, divisor_sigma, primerange, factorint
from math import gcd, isqrt
from fractions import Fraction
cores=[405,585,735,855,1125,1215,2295,3105,3375,5145]
for C in cores:
 ds=[int(d) for d in divisors(C)]; s=sum(ds[:-1]); S=s+C
 sums={0}
 for d in ds[:-1]: sums |= {x+d for x in sums}
 holes=[x for x in range(s//2+1) if x not in sums]
 F=1+max(holes) if holes else 0
 W=s-2*F+1
 assert all(x in sums for x in range(F,s-F+1))
 delta=max(y-x for x,y in zip(sorted(sums),sorted(sums)[1:]))
 Q,R=W+1,2*W+1
 pool=[int(q) for q in primerange(Q,R+1) if C%q]
 value=Fraction(S,C); m=0
 while value<=2:
  q=pool[m];m+=1;value*=Fraction(q,q-1)
 # For any support of >=m bases, first two q and largest q dominate its 1-to-2 separation.
 worst=max(pool[i]+pool[i+1]-pool[i+m-1] for i in range(len(pool)-m+1))
 assert worst<=W
 smallest_max=pool[-m]
 amax=F+smallest_max
 smallest_divisor=ds[1]; largest_prime=max(factorint(C))
 beta=Fraction(1)+Fraction((m-1)*Q,R)
 assert beta>=largest_prime and (S-1)*beta>=R*max(1,delta)
 # Symmetric cardinality levels 1..m-1, increasing width lower bound.
 assert W+(m-2)*Q>=C
 coefficient=m-2-smallest_divisor
 assert W+coefficient*(Q if coefficient>=0 else smallest_max)>=0
 assert C*Q**m>amax
 old=sums|{C+x for x in sums}
 d=gcd(S,2*C);g=S//d
 reasons={}
 for E in range(d,amax,d):
  if E in old: reason='old'
  elif isqrt(C)**2 != C and E%2: reason='parity'
  elif S%4==0 and E%4!=2: reason='mod4'
  elif any((E//d)%r==0 and r not in pool for r in factorint(g)): reason='forced base'
  else:
   allowed=[q for q in pool if q>E or E-q not in old]
   upper=Fraction(S,C)
   for q in allowed:upper*=Fraction(q,q-1)
   if upper<=2:reason='singleton'
   else:raise AssertionError((C,E,'unresolved'))
  reasons[reason]=reasons.get(reason,0)+1
 print(C,'Q,R,m,F,W,D1,Amax',Q,R,m,F,W,worst,amax,'filters',reasons)
