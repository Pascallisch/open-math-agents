"""Exact constants and algebraic coefficient controls for the late-pair proof."""
from fractions import Fraction as F
from math import prod

C=906465
S=786975
G=92
W0=C*393401*393403
assert W0==140289176831443395
assert S*1000>868*C
assert 3*(C-S)<S
assert F(4,3)*(S-368)>C
assert (S*393401*393403-183)//2==60898145508610371
assert (W0-393)*210>52*4*W0
assert (W0-813)*630>105*4*W0
assert 2*(C-S)*W0+183*C<C*W0
assert F(W0-603,2)>F(499,1000)*W0
r_if210=F(104)/(105-F(1000,499))
r_if420=F(104)/(210-F(1000,499))
assert r_if210<F(102,100) and r_if420<F(51,100)
assert F(104,105)*W0<W0-393
assert F(40872*41265,W0-41265)<1
assert (W0-392)*1000>999*W0 and (W0+40872)*1000<1001*W0
assert F(3,1000)*F(1001,1000)*W0**2+800*W0<F(999,1000)**2*W0**2
assert F(1998,1000)*F(999,1000)*W0**2-800*W0>F(199,100)*W0**2
assert F(998,1000)*F(1998,1000)*W0**2>800*W0
assert F(999,1000)**3*W0**3>F(99,100)*W0**3
assert 630*(W0-813)>420*W0

t=105
variance=F(t*(t*t-1),3)
mean2=F(5460*5460,t)
assert variance==385840 and variance+mean2==669760
A3low=variance+mean2-385840+5460-2*392*t-t
assert A3low==206955
a3cap=t*(41000**2+3*41000+1)+385840
r_cap=(2*t+1)*2*41001**4 + t*(48*41000**2+128)
assert a3cap<2*10**11 and r_cap<2*10**21
assert F(a3cap,W0)+F(r_cap,W0**2)<F(1,2)
assert A3low-F(r_cap,W0)>F(1,2)
assert W0**101>400*2**105

# Independent rational controls of the sign cancellation. The W+c_i are
# formal block sizes in these controls, not a claimed prime factorization.
for shift,expected in ((0,1),(2,-1),(-2,1)):
    cs=[2*(j-52)-52 for j in range(t)]
    if shift>0:cs[-1]+=shift
    if shift<0:cs[0]+=shift
    ps=[W0+c for c in cs]
    assert len(set(ps))==t and all(p%2 for p in ps)
    ratio=F(W0-105,W0)*prod(F(p**3+p**2+p+1,p**3) for p in ps)
    a2=-5460-sum(cs)
    a3=-385840+sum(c*c-c for c in cs)
    assert (a2,a3)==(0,289380) if shift==0 else a2==-shift
    assert (ratio-1)*expected>0
    if expected==1:assert ratio-1>F(1,2*W0**3)
    print("formal sign control; fixed exponent=3:",shift,"A2",a2,"A3",a3,"sign",expected)
print("all exact shell and overlap constants pass; t<=105 cases return to represented actual excess")
