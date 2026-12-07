"""P12 structural checks: congruence, least-residue bound, divisor->r map, heuristic density."""
import random, gmpy2
from fractions import Fraction as F
from params import cases, derived
from math import gcd
for name in cases:
    D = derived(*cases[name]); A,B,d,y,g,K,T,L,R = (D[k] for k in 'A B d y g K T L R'.split())
    assert B == A + d and gcd(A, d) == 1 and gcd(T, L) == 1
    # j bound (uniform): W/(g r^3) is decreasing in r for r>=y, so jmax = floor(W(y)/(g y^3))
    jmax = (K + T*y)//(g*y**3)
    c0 = (157 - A) % d
    print(f"[{name}] digits: A={len(str(A))} d={len(str(d))} L={len(str(L))};  y={y}  R={R}")
    print(f"   jmax={jmax}  (< d: {jmax < d}, < g: {jmax < g});  jmax/d = {float(F(jmax, d)):.3e}")
    # congruence necessity check on random r: j*U == 157-A (mod d) whenever x | W  <=>  W*U^-1... verify the algebra:
    for _ in range(2000):
        r = random.randint(y, R); U = (r+1)*(r*r+1); x = d*r**4 - A*(1+r+r*r+r**3); W = K + T*r
        assert x % d == (-A*U) % d and W % d == (A*(A-157)) % d          # => j*U = 157-A mod d when x j = W
        assert x > g*r**3
    # heuristic expected number of r passing the least-residue test: sum_r min(1, jb(r)/d), jb(r)=W(r)/(g r^3)
    # ~ integral_y^R (K/(g d r^3) + T/(g d r^2)) dr
    exp = F(K, 2*g*d*y*y) + F(T, g*d*y)
    print(f"   heuristic expected survivors of the least-residue sieve over all r in [y,R]: {float(exp):.3e}")
    # divisor -> unique r map: W = 0 mod x  =>  r = -K*T^{-1} mod x  (0<r<x)
    def r_of(x): return (-K * pow(T, -1, x)) % x
    # planted control: x=x(r0) divides W(r0)*? -> construct W' with same structure is impossible; check map on x(r0) itself:
    r0 = y + 12345; x0 = d*r0**4 - A*(1+r0+r0**2+r0**3)
    assert (K + T*r0) % x0 != 0 or r_of(x0) == r0
    # synthetic planted: K' = j*x0 - T*r0 for j=7 makes x0 | K'+T r0; map must return r0
    Kp = 7*x0 - T*r0; assert ((-Kp*pow(T, -1, x0)) % x0) == r0
    print("   congruence algebra verified on 2000 random r; divisor->r map verified on a planted K'")
