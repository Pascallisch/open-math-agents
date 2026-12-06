"""Exact signed algebra and exponent checks; not a search over actual cores."""
from fractions import Fraction as F
from math import gcd
import sympy as s

j,T,S,r,E = s.symbols('j T S r E')
a=S-(j-E)*T
F2=S*S-(j-E)*T*S+j*j*T*T
# Polynomial admits reduction by replacing jTr with a in the multiplied
# signed quadratic, after reduction of 2Aq^4 modulo q^4.
assert s.expand(a*a+(j-E)*T*a+j*j*T*T-F2)==0
assert s.expand(4*F2-(2*S-j*T)**2-3*j*j*T*T-4*E*T*S)==0
print("2 signed symbolic controls")

counts={-1:0,0:0,1:0}
for A in range(5,120,2):
 for q in (5,7,11,13,17,19,23):
  for r in (11,13,17,19,23,29):
   if not (r>q and gcd(A,q*r)==1):continue
   Q=q**4; T=q-1; B=A*Q
   for S in (A,2*A-3,2*A-1,2*A+1,3*A):
    U=S*sum(q**i for i in range(5))
    d2=2*B-U; j=2*B-r*d2
    E=U*(r*r+r+1)-2*B*r*r
    assert d2==j*(r+1)-E
    assert j*(r*r+r+1)==2*B+E*r
    assert (j*T*r-S+(j-E)*T)%Q==0
    z=S*S-(j-E)*T*S+j*j*T*T
    assert z%Q==0
    if E>=0 or S>=2*abs(E)*T:
     assert z>0
    counts[(E>0)-(E<0)]+=1
assert counts[-1] and counts[1]
print(counts, "negative, zero and positive exact formal signed remainders")

assert (3+4*(3+F(5,4))/3)/2==F(13,3)
assert 3*F(7,5)==F(21,5)<F(13,3)
ntests=0
for z in [F(13,3)+F(i,600) for i in range(1,101)]:
 eta=F(9,2)-z
 assert 0<=eta<F(1,6)
 for m in range(11):
  y=F(3,2)-eta*m/20
  assert max(7+y,4+3*y,1+5*y)-2*z<=F(17,2)-2*z<0
  assert 7+4*y-3*z<=13-3*z<0
  assert -1+3*eta/2 < 1-y
  ntests+=1
print(ntests,"exact correlated exponent controls; signed-positive endpoint 5/4")
