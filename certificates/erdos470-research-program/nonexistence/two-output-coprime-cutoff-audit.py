"""Exact pointwise envelope; conditional on cited NL and Goormaghtigh results."""
from fractions import Fraction as Q
from math import isqrt

def prime(p):
 return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
C=Q(4,3)*Q(8,7)*Q(32,31)*Q(128,127)
R=Q(4,3*(2**13-2))
def upper(p):
 a=19531;b=max(317,p*p+p+1);m=min(a,b)
 z=R+Q(m,m-1)*(Q(a,a-1)*Q(b,b-1)-1)
 ex=1+z+z*z/(2*(1-z/3))
 corr=Q(p*p,p*p-1) if p in (31,127) else Q(p,p-1)
 return C*ex*Q(5,4)*corr
rows=[p for p in range(11,354,2) if prime(p) and upper(p)>=2]
print('second bases not excluded:',rows)
print('all larger inputs 113..353 excluded:',all(upper(p)<2 for p in range(113,354,2) if prime(p)))
print('bound at 109 <',float(upper(109)),'bound at 113 <',float(upper(113)))
