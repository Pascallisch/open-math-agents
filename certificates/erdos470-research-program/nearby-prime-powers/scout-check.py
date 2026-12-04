"""Independent exact tests of the nearby-prime equations and odd-exponent jets."""

from fractions import Fraction
from math import gcd, isqrt, prod
import sys

from sympy import Poly, QQ, cancel, expand, factorint, n_order, symbols


x = symbols("x")


def pair(a, b, d):
    f = Poly(x**a * (x + d)**b, x, domain=QQ)
    sums = sum(x**i for i in range(a + 1)) * sum(
        (x + d)**i for i in range(b + 1)
    )
    return f, Poly(sums, x, domain=QQ)


def reduce_local(poly, ell):
    values = []
    for coefficient in poly.all_coeffs():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        assert denominator % ell
        values.append(numerator * pow(denominator, -1, ell) % ell)
    return Poly.from_list(values, x, modulus=ell)


def special_even():
    f, g = pair(5, 2, 2)
    raw = abs(int(f.resultant(g)))
    denominator, B = f.invert(g).clear_denoms()
    H = (f * B - denominator).exquo(g)
    assert f * B - g * H == Poly(denominator, x, domain=QQ)
    assert (raw, denominator, raw // denominator) == (7_411_887, 50_421, 147)
    assert reduce_local(B, 3) == Poly(x * (x + 1)**5, x, modulus=3)
    assert reduce_local(H, 3) == Poly(x**6, x, modulus=3)
    pairs = [(i, int(B.eval(i) % 3), int(H.eval(i) % 3)) for i in range(3)]
    print("(5,2), d=2: raw, reduced, divisor", raw, denominator, raw // denominator)
    print("B coefficients high to low", list(map(int, B.all_coeffs())))
    print("H coefficients high to low", list(map(int, H.all_coeffs())))
    print("(x,B,H) mod 3", pairs)


def unequal_odd():
    count = 0
    exceptions = []
    for a in (1, 3, 5, 7):
        for b in (1, 3, 5, 7):
            if a == b:
                continue
            large, small = max(a, b) + 1, min(a, b) + 1
            for d in (2, 4, 6, 8):
                if (d, large) == (2, 6):
                    ell = {2: 7, 4: 5}[small]
                else:
                    ell = next(
                        q for q in factorint(d**large - 1) if n_order(d, q) == large
                    )
                f, g = pair(a, b, d)
                f, g = reduce_local(f, ell), reduce_local(g, ell)
                common = f.gcd(g)
                assert common.degree() == 1
                root = int(-common.nth(0) % ell)
                assert g.diff().eval(root) % ell
                if (d, large) == (2, 6):
                    exceptions.append((a, b, ell, root))
                count += 1
    print("unequal odd simple collisions", count, "exceptional (a,b,ell,root)", exceptions)


def equal_odd():
    # A negative d also checks the d-1 direction after swapping the inputs.
    tests = [(1, 2), (3, 4), (5, 2), (5, 8), (7, 24), (9, 14), (11, 80), (17, 8)]
    count = 0
    for e, gap in tests:
        for d in (gap, -gap):
            f, g = pair(e, e, d)
            L = -g.invert(f)
            assert (g * L).rem(f) == Poly(-1, x, domain=QQ)
            for ell, h in factorint(abs(d + 1)).items():
                ell, h = int(ell), int(h)
                unit = (d + 1) // ell**h
                J = L.mul_ground((e + 1) * ell**(h * e))
                c = 2 * pow(unit, -e, ell) % ell
                expected = Poly(c * x**(e - 1) * (x + d)**e, x, modulus=ell)
                assert reduce_local(J, ell) == expected
                good = [j for j in range(ell) if j * (j + d) % ell]
                assert all(J.eval(j).as_numer_denom()[0] % ell for j in good)
                print("equal-odd jet (e,d,ell,h,c,unit classes)", (e,d,ell,h,c,len(good)))
                count += 1
    print("equal odd nonzero jet identities", count)


def singleton():
    p, d, j = symbols("p d j")
    q, M = p + d, d**2 - 1
    m, T, n = p + q, (p + 1) * (q + 1), p * q
    assert expand(T * (m - 1) - n * (m + 3) - M) == 0
    A = (j * T + 2 * (m + 3)) / (2 * M)
    sigma = (j * n + 2 * (m - 1)) / M
    assert cancel(sigma * T - 2 * A * n - 2) == 0
    pell = (2*j*(p + 1) + j*d + 4)**2 - 8*j*M*A - (d**2*j**2 - 8*j + 16)
    assert cancel(pell) == 0
    assert [k for k in range(6) if (2*k + 2*(0 - 1)) % 3 == 0] == [1, 4]

    p, q, y = 71, 73, 451
    A, n, T = y*y, p*q, (p + 1)*(q + 1)
    assert gcd(A,n) == 1 and (A*n + 1) % T == T//2
    sigma = (1 + 11 + 11**2) * (1 + 41 + 41**2)
    assert 11*41 == y and 2*(A*n + 1)//T != sigma
    print("singleton symbolic identities", 3, "twin j mod 6: square 1, nonsquare 4")
    print("square control (p,q,A,T,(An+1)%T,actual sigma,required sigma)",
          (p,q,A,T,(A*n+1)%T,sigma,2*(A*n+1)//T))

    primes = [r for r in range(11, 14000, 2) if r % 12 in (1,11)
              and all(r % k for k in range(3, isqrt(r) + 1, 2))]
    first_four = prod(primes[:4])
    ceiling = Fraction(prod(primes[:794]), prod(r - 1 for r in primes[:794]))
    target = 2 - Fraction(3, first_four)
    following = ceiling * Fraction(primes[794], primes[794] - 1)
    assert ceiling < target < following
    assert Fraction(299, 240) < 2 - Fraction(3, 11)
    assert first_four == 121693 and primes[794] == 13513
    digits = len(str(4 * prod(primes[:795])**4))
    print("exceptional phase: ranks y,N and lower digit count", 795, 797, digits)
    print("floor(10^12 times 794-product, target, 795-product)",
          *(int(10**12 * z) for z in (ceiling, target, following)))
    assert digits == 11584


def saturation():
    u,v,r,s,A,S = symbols("u v r s A S")
    relation = S*(u*r-1)*(v*s-1) - (2*A*r*s+2)*(u-1)*(v-1)
    first = (S*u*v-2*A*(u-1)*(v-1))*r*s
    correction = S*(v*s+u*r-1) + 2*(u-1)*(v-1)
    assert expand(first-correction-relation) == 0
    q,w,H,S = symbols("q w H S")
    one = (S*q-2*H*(q-1))*w-S-2*(q-1)
    assert expand(one - (S*(q*w-1)-(2*H*w+2)*(q-1))) == 0
    print("uniform saturation identities", 2)


if __name__ == "__main__":
    sys.set_int_max_str_digits(0)
    special_even()
    unequal_odd()
    equal_odd()
    singleton()
    saturation()
