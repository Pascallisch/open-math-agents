#!/usr/bin/env python3
"""Thing 2: exact arithmetic for the variable prime-prefix obstruction."""
from math import gcd,isqrt
from fractions import Fraction
P=1000000033;L=104
assert P>=2 and all(P%d for d in range(2,isqrt(P)+1))
B,C,c=104*(P+1),105*P,157
assert 0<c<B<C<2*B and gcd(B,C)==1
kappa=Fraction(105,104);X=Fraction(C,B)
delta=kappa-X
assert delta==Fraction(105,104*(P+1))
# From v_sep > (P+1)/210, the old small-shift condition is impossible.
assert 4*c*L*(P+1)>210*B
# Both rational-anchor comparisons and the contradiction have strict room.
assert P+1>=8*105*104*L**2
assert Fraction(157*4*104*L,104*(P+1))<1
assert 6*105*104*L**2<P
assert all(Fraction(r,r-1)>kappa for r in [3,5,7])
print('prime prefix',P,'L',L,'B,C,c',(B,C,c),'anchor error',delta,'anchor threshold',8*105*104*L**2)
