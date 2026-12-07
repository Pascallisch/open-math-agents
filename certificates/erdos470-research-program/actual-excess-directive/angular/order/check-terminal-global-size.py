"""Reconstruct the fixed-prefix contradiction and the all-height threshold."""
from fractions import Fraction
from math import gcd, isqrt, prod

blocks = [(317,4),(631,1),(1319,2),(1423,1),(1447,1),(1453,1),
          (1471,1),(1531,1),(1543,1),(163417,1),(17751121,1)]
A = 104 * prod((p**(e+1)-1)//(p-1) for p,e in blocks)
B = 105 * prod(p**e for p,e in blocks)
t = 1000000000000000079
C, D = A*(1+t+t*t), B*t*t
d = D-C
assert d>0 and gcd(C,d)==1
R = C//d+1
K = C*C+(C-157)*d
upper = (C+isqrt(K))//d + (C*(R+1)-157)//(d*R-C)
lower = (157*pow(C,-1,d)-1)%d
assert upper == 1400951115703358420391129302407
assert lower == 74897803046461003662789858619396986809391316269560216290319202346860043050
assert upper < lower
T = 10**35
R = A//(B-A)+1
U = Fraction(A*T,T-1)
den = (B-U)*R-U
assert U<B and den>0
r_max = int(2*U/(B-U)+Fraction(1,2))
s_max = int(U*(R+1)/den)
assert (r_max,s_max)==(691748969624276,2099257229582019743490907673103)
assert max(T,A*(r_max+1)*(s_max+1)+1)<5098*10**94
print('Fixed prefix impossible. Varying prime t < 5.098 × 10^97 at every height for this seed.')
