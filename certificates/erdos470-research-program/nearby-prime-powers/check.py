"""Replay exact bounds and symbolic controls. Requires Python 3 and SymPy."""
from fractions import Fraction
from math import prod
from sympy import Poly, cyclotomic_poly, expand, factorint, invert, n_order, primerange, symbols

x, d, j, z = symbols('x d j z')
v = x + d
T = (x + 1) * (v + 1)
M = d**2 - 1
m = x + v
assert expand(T*(m-1)-x*v*(m+3)-M) == 0
assert expand((2*j*(x+1)+j*d+4)**2 - (d*d*j*j-8*j+16)
              - 4*j*(j*T+2*(m+3))) == 0
A = 451**2
assert (A*71*73+1) % ((71+1)*(73+1)) == 2664

allowed = [int(p) for p in primerange(5, 13514) if p%12 in (1, 11)]
assert len(allowed) == 795 and allowed[-2:] == [13499,13513]
first_four = prod(allowed[:4])
saturated = prod(Fraction(p,p-1) for p in allowed[:-1])
assert prod(Fraction(p,p-1) for p in allowed[:3]) == Fraction(299,240) < 2-Fraction(3,11)
assert saturated < 2-Fraction(3,first_four) < 2 < saturated*Fraction(13513,13512)
least_root = prod(allowed)
assert 10**2895 <= least_root < 10**2896
assert 10**11583 <= 4*least_root**4 < 10**11584
print('Square exception: 795 distinct primes in y, 797 in N, at least 11584 decimal digits.')

def geom(base, exponent):
    return sum(base**i for i in range(exponent+1))

def bezout(a,b,gap):
    f = Poly(x**a*(x+gap)**b,x)
    g = Poly(geom(x,a)*geom(x+gap,b),x)
    resultant = abs(f.resultant(g))
    assert resultant == abs(geom(gap,b)**a * geom(-gap,a)**b)
    B = (invert(f,g)*resultant).set_domain('ZZ')
    H = (f*B-resultant).exquo(g)
    return resultant,B,H

tested = 0
for gap in (2,4,8,14):
    for a in range(1,8):
        for b in range(1,8):
            resultant,B,H = bezout(a,b,gap)
            if (a,b,gap)==(5,2,2):
                assert resultant//147==50421
                assert (B.exquo_ground(147)-Poly(x*(x+1)**5,x)).trunc(3).is_zero
                assert (H.exquo_ground(147)-Poly(x**6,x)).trunc(3).is_zero
            if a==b and a%2:
                for sign in (-1,1):
                    for ell,h in factorint(gap+sign).items():
                        unit_input=next(n for n in range(2,100) if n%ell and (n+gap)%ell)
                        observed=Fraction(int(H.eval(unit_input)),int(resultant))
                        assert observed.denominator%(ell**(a*h+factorint(a+1).get(ell,0)))==0
                        assert observed.denominator%(ell**(a*h+factorint(a+1).get(ell,0)+1))
            tested+=1
print('Exact Bezout and matched-odd valuation replays for',tested,'gap/exponent triples.')
for gap in (4,6,10,12):
    for order in range(3,19):
        phi_value=int(cyclotomic_poly(order,x).subs(x,gap))
        primitive=prod(p**e for p,e in factorint(phi_value).items() if n_order(gap,p)==order)
        assert 3*primitive>(gap-1)**2
print('Primitive cyclotomic part inequality replayed for 64 order/gap pairs.')
