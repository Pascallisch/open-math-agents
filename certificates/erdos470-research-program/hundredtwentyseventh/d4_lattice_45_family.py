"""Exact controls for the all-height 3^a 5^b p^e exclusion."""
from fractions import Fraction as F
from sympy import divisor_sigma,divisors
M=45;S=int(divisor_sigma(M));s=S-M
assert S==78 and 2*M-S==12
bits=1
for d in divisors(M):
 if d<M:bits|=bits<<int(d)
holes=[j for j in range(s+1) if not bits>>j&1]
assert holes==[2,7,11,22,26,31]
assert all(bits>>j&1 for j in range(0,s+1,3))
for p,l,u in ((7,F(71,57),F(9,7)),(11,F(59,133),F(5,11)),(13,F(41,183),F(3,13))):
 assert F(15)-F(16*p*p,p*p+p+1)==l
 assert F(15)-F(16*(p-1),p)==u
 # Auxiliary numerical checks of exact inequalities used in the proof.
 if p==7:assert 9*(5*l-3)>24
 if p==11:assert 27*(25*l-3)>124
 if p==13:
  assert F(80)-F(96,183)>25*F(16,13)
  assert F(80)<125*F(64,61)
  assert 81*(25*l-3)>124
print('M=45 sigma, deficiency, lattice 3-multiples:',S,2*M-S,list(range(0,s+1,3)))
print('proper-sum holes:',holes)
for p in (7,11,13,17):
 print('M=45·p, p and exact deficiency:',p,2*M*p-int(divisor_sigma(M*p)))
# Targeted positive-control box; all-height proof is in the note.
for p in (7,11,13,17):
 for a in range(1,5):
  for b in range(1,5):
   for e in range(1,5):
    n=3**a*5**b*p**e
    assert 2*n-int(divisor_sigma(n))!=12
print('all T endpoints and finite arithmetic controls: PASS')
