from fractions import Fraction
from math import prod
J=Fraction(317,316)*Fraction(631,630)*Fraction(947,946)**4
T=Fraction(105,104);gap=T-J
assert J==Fraction(160874991688526987,159438124735908480)
assert gap==Fraction(1250495207947969,2072695621566810240)>0
K=104*948**6
assert K==75488946289787437056

def ceilroot(n,k):
 lo,hi=0,1
 while hi**k<n:hi*=2
 while lo+1<hi:
  m=(lo+hi)//2
  if m**k<n:lo=m
  else:hi=m
 return hi

p=10000; z=ceilroot(K*p,64);Z=K*p
margin=Fraction(105*(p-1),104*p)-J*Fraction(Z-1,Z-3)
assert z==3 and z**32>=948 and z**64>=K*p and margin>0
print('J=',J,'target_minus_J=',gap)
print('K=',K,'p0=',p,'z0=',z,'tail_margin=',margin)
for p in (359683477262617,1000000000000000079,2571094601391230315899098709,2571094601391230315899096481):
 z=ceilroot(K*p,64)
 print('control_p=',p,'z=',z,'certified_bound_applies_only_to_exact_solution=True')
# Explicit obstruction to replacing the 6 in this elementary saturated envelope by 7.
J7=J*Fraction(947,946)
assert J7>T
print('seven_same_saturation_bound_exceeds_target=',J7>T)
