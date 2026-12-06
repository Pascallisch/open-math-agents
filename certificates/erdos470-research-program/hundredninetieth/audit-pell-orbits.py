"""Integer-only certificate for the remaining positive quotient."""
from math import isqrt
import sympy as s
X,j,y,r,F,Z=s.symbols('X j y r F Z')
original=28*r*r-98-F*(336*(r+2)-j*X)
quartic=(8232-7*j)*X*X+(2352+j)*X+84
assert s.expand(6*original.subs({r:y+6*F}).subs(F,(7*X-1)/6)-168*y*y+quartic)==0
N=2920513
assert s.expand((574*X+1723)**2-123*28**2*(287*X*X+1723*X+42)/84-N)==0
assert 122**2-123*11**2==1
assert 123>11**2 and 123*11**2<122**2 and N<1710**2
assert 244*1710<22*19000
pairs=[]
for B in range(19001):
    k=N+123*B*B; A=isqrt(k)
    if A*A==k:pairs.append((A,B))
assert pairs==[(7010,613),(25831,2324)]
p=61; period=27720
assert s.isprime(p) and pow(7,period,p)==1 and pow(7,-2,p)*49%p==1
wanted=(574*pow(7,-2,p)+1723)%p
assert wanted==18
for aa,bb in pairs:
    a,b=aa%p,bb%p;seen=set();orbit=[]
    while (a,b) not in seen:
        seen.add((a,b));orbit.append(a)
        a,b=(122*a+1353*b)%p,(11*a+122*b)%p
    assert len(seen)==4 and sorted(orbit)==[5,28,33,56] and wanted not in orbit
    print('reduced pair',aa,bb,'first coordinates mod 61',sorted(orbit),'required',wanted)
from fractions import Fraction as R
X=R(1,49);j=1094;F=(7*X-1)/6
assert ((8232-7*j)*X*X+(2352+j)*X+84)/168==R(47,49)**2
for r in (R(5,49),-R(89,49)):
    assert 28*r*r-98==F*(336*(r+2)-j*X)
print('the two rational roots at formal e=-2:',R(5,49),-R(89,49))
