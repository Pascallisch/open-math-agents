"""Verify the symbolic descent and all fixed numerical margins."""
import json
from fractions import Fraction
from math import isqrt, prod
from sympy import expand, integer_nthroot, rem, symbols
from cofactor_pair_window import primes


u,p,q,v,j,t,h=symbols('u p q v j t h')
c=u+1
d=u*p+c
m=u**3*t+c**2*(u**2+c)
defect=(p-u)*p**2-t
assert expand(rem(u**3*defect+m,d,p))==0
epsilon=t*(p-u)-u*(u+v)
eps_numerator=c*(u+v)*p+u*(c-j)*p+c*(c-j)-t*(d-t)
assert expand(epsilon*p**2-eps_numerator -
              (t*((p-u)*p**2-t+d)-(p*(u+v)+c-j)*d))==0
rhs=(v-3)*u**2+p-4*u-2+t*c+u*epsilon
assert expand(u*(d*(t-h)-rhs)-(m-d*(u*h+1)))==0
old_v=11011
gamma=819
V=old_v*gamma
S=V-gamma
assert S-old_v-1>old_v and S>6
bound=Fraction(old_v,S)+Fraction(1,3)+Fraction(3,S)+Fraction(4,S*S)+Fraction(1,S)
assert bound<1
# Independently bound all actual stationary cofactors with the empty old gap.
ps=primes(V+1,V+100000)
sat=prod(Fraction(a,a-1) for a in ps[:409])
stationary_margin=22022-22021*sat
assert stationary_margin>Fraction(1,V*V)
min_p=2*old_v*prod(a*a for a in ps[:410])
import sys
sys.set_int_max_str_digits(0)
digits=(len(str(min_p)),len(str(integer_nthroot(min_p//8,3)[0])),
        len(str(isqrt(min_p//3))))
assert digits==(5708,1903,2854)
print(json.dumps(dict(symbolic_remainders=[0,0,0],
                      upper_bound=[bound.numerator,bound.denominator],
                      nontrivial_core_rank_at_least=410,
                      first_prime=ps[0],prime_409=ps[408],prime_410=ps[409],
                      digits_p=digits[0],digits_u_21=digits[1],
                      prior_digits_u_22=digits[2]),separators=(',',':')))
