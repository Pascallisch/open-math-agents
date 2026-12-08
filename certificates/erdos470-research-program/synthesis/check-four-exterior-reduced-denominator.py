"""Exact checks of coefficients and denominator arithmetic. No candidate search."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def first_coefficients(c, a):
    # Expand ∑_{j=0}^a [v/(1+c*v)]^j through v^3.
    from math import comb
    return [1]+[sum((-c)**(n-j)*comb(n-1,j-1) for j in range(1,min(a,n)+1))
                for n in range(1,4)]


for shifts, h_lo, h_hi in [((2,4,8),35,57),((-2,2,4),9,24),
                            ((-2,2,8),41,64),((-2,4,8),45,72)]:
    vals=[]
    for heights in product((1,2,3),repeat=3):
        poly=[1,0,0,0]
        for c,a in zip(shifts,heights):
            factor=first_coefficients(c,a)
            poly=[sum(poly[i]*factor[n-i] for i in range(n+1)) for n in range(4)]
        k=3+sum((a>=2)-c for c,a in zip(shifts,heights))
        h=1+2*(k-3)+sum(c*c-2*c*(a>=2)+(a>=3) for c,a in zip(shifts,heights))
        assert poly==[1,3,k,h] and -11<=k<=2
        vals.append(h)
        for core,offset in [(1155,36),(385*317*3,48),(385*731*3,1212)]:
            g=gcd(core,offset);A=offset//g;B=core//g
            F=Q(core*(core+offset),3*offset)+Q(core*core*k-9*core*(core+offset),9*offset**2)
            assert 9*A*A*F==3*A*B*(A+B)*g+B*B*k-9*B*(A+B)
    assert (min(vals),max(vals))==(h_lo,h_hi)
assert 49-Q(3,5)*6*Q(6,5)-Q(81,625)>44
print("All 108 offset/height masks, reciprocal sign bound, and lattice controls pass.")

# Exact cross-products for the transfer of R367's quadratic inequality.
from math import isqrt
for n, exponent, divisor, floor in [(153749,4,1,2318172),
                                     (192199,5,1,158817120),
                                     (269099,7,256,61957202388)]:
    num = 1155*n**exponent
    den = divisor*100**exponent
    assert num > 201*21600**3*den
    t = isqrt(num//(1201*den)) + 1
    assert next(u for u in range(t,t+37) if u%36 in (0,24)) == floor
print("Three conditional quadratic floors checked; rank-four height premise applies only to the third.")
