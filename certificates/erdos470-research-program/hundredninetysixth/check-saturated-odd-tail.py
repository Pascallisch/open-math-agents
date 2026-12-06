"""Exact integer check of the Duet gap's stronger distinct-input bound."""
from fractions import Fraction as F
B=9*313*17047**4*2159636974787**2
S=13*157*95467*84453435623223761*48854911779665276071
assert 2*S*71**22 < (2*B-8)*70**22
W=F(1,71**313)+F(1,73**313)+F(1,83**313)+F(1,624*83**312)
lower=1/(S*W)
assert B*lower.numerator**312 > 10**166821*lower.denominator**312
assert B*71**(312*288)>10**166054
assert B*71**(312*313)>10**166054*(287*S)**312
print('rank lower bound 23; branch-free lower bound C>10^166821 checked')
print('Duet earlier 166054 bound independently verified by the 288 threshold split')
