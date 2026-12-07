from fractions import Fraction as F
from math import gcd

# Independent exact checks for the director's q=5, b=1 extension.
for r,L in ((11,401),(13,127),(17,127),(19,127)):
    alpha_bound=9*(r*r+r+1)
    z=9**3
    W=z**8
    residual=F(4,3)/(F(6,5)*F(r,r-1))
    assert alpha_bound*(L+1)**3 <= W
    assert L+1 <= z**4
    assert F(L,L-1)**3*F(W-1,W-3) < residual
    s_plus=398 if r==11 else 127
    assert alpha_bound*s_plus < 9**6
    print('r',r,'virtual L',L,'cost and index verified;',alpha_bound,'*',s_plus,'<',9**6)
    a,d=18*(r+1),20*r
    g=gcd(a,d)
    print('  c=1 reduced numerator/denominator:',a//g,d//g)
    assert (a//g>=81)==(r==17)
