"""A finite all-shape seam control and symbolic checks using exact polynomials."""
from math import isqrt
from fractions import Fraction
from sympy import expand, symbols


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


S,p,u,z=symbols('S p u z')
e=S*((p+1)*(u+1)*(z+1)-p*u*z)-p*u*z
Y=p-3*S
C1=3*S*(3*S+1)
assert expand(C1-Y*(Y-1)-p*(6*S-p+1))==0

theta,w,M=symbols('theta w M')
t=[-(1+theta)*w/3,(2*theta-1)*w/3,(2-theta)*w/3]
assert expand(sum(t))==0
assert expand(sum(d*d for d in t)-2*(1-theta+theta**2)*w**2/3)==0
assert expand(-(t[0]+t[1])-(2-theta)*w/3)==0
G=1-theta+theta**2
assert expand(4*G-(1+theta)**2-3*(1-theta)**2)==0
assert expand((1+theta)**2-3*G-(2*theta-1)*(2-theta))==0
assert expand(2-theta-G-(1-theta**2))==0
print('Variance, smallest row, residue of C1, and all endpoint bounds verified symbolically.')

# This is a control of the exact angular equation, using prime bases.
# No compatible deficient core is asserted.
h=512
S0=h*h+5*h//4+1
p0,u0,z0=3*S0-2*h,3*S0+h,3*S0+h+2
assert S0%4==1 and all(prime(t) for t in (p0,u0,z0))
assert [t%3 for t in (p0,u0,z0)]==[2,2,1] and p0+u0+z0==9*S0+2
w0=z0-p0
true_e=S0*((p0+1)*(u0+1)*(z0+1)-p0*u0*z0)-p0*u0*z0
C=S0*(1+p0+u0+z0)
F=p0*((p0-S0-1+w0-1)//w0)
x,y=true_e-p0*u0,C-true_e
assert C-F < true_e < p0*u0+F and 0<x<F and 0<y<F
for tag,target in (('mixed remainder',x),('singleton omission',y)):
    count,rem=divmod(target,p0)
    print(tag,'target',target,'count',count,'residue',rem,'max reached',S0+count*w0)
    if tag=='mixed remainder':
        z_count=max(0,(rem-S0+w0-1)//w0)
        unit=rem-z_count*w0
        assert 0<=z_count<=count<=S0 and 0<=unit<=S0
        assert true_e==p0*u0+(count-z_count)*p0+z_count*z0+unit
        print('physical normalized digits: mixed pu=1, p=',count-z_count,'z=',z_count,'unit=',unit)
    else:
        assert rem>S0+count*w0
print('Prime triple',p0,u0,z0,'S',S0,'exact e',true_e,'F',F,'C1 mod p',C%p0)

# General family containing this check, with theta -> 1, lambda -> 6.
h=symbols('h')
s=h*h+5*h/4+1
p,u,z=3*s-2*h,3*s+h,3*s+h+2
e=s*((p+1)*(u+1)*(z+1)-p*u*z)-p*u*z
C=s*(1+p+u+z)
for val in (e-p*u,C-e):
    poly=expand(val).as_poly(h)
    assert poly.degree()==3 and poly.LC()==Fraction(3,2)
print('Both formal seam remainders have leading term 3h³/2, between the two original interval bounds.')
