"""Independent necessary-condition table for cancellation at 1 <= E <= 30."""

from functools import cache
from math import gcd, isqrt

from sympy import Poly, QQ, factorint, symbols


x = symbols("x")


def geom(z, exponent):
    return (z**(exponent + 1) - 1) // (z - 1)


def has_outside_prime(n, bad):
    while (shared := gcd(n, bad)) > 1:
        n //= shared
    return n > 1


def simple_collision(E, a, b, g0, g1):
    # The two roots of x^a(x+d)^b are distinct at every relevant odd prime.
    at_zero = E * g1 * (b + 1 if a > 1 else 1)
    at_minus_d = E * g0 * (a + 1 if b > 1 else 1)
    return has_outside_prime(g0, at_zero) or has_outside_prime(g1, at_minus_d)


@cache
def coefficients(d, a, b):
    f = Poly(x**a * (x + d)**b, x, domain=QQ)
    g = Poly(sum(x**i for i in range(a + 1))
             * sum((x + d)**i for i in range(b + 1)), x, domain=QQ)
    M, B = f.invert(g).clear_denoms()
    H = (f*B - M).exquo(g)
    assert f*B - g*H == Poly(M, x, domain=QQ)
    assert M % 2 == 1
    assert all(c.q == 1 for c in B.all_coeffs() + H.all_coeffs())
    return int(M), B, H


def unit_roots(B, H, d, ell, exponent):
    roots = [i for i in range(ell) if i*(i+d) % ell
             and B.eval(i) % ell == 0 and H.eval(i) % ell == 0]
    modulus = ell
    for _ in range(1, exponent):
        if not roots:
            break
        next_modulus = modulus * ell
        roots = [j for i in roots for j in range(i, next_modulus, modulus)
                 if B.eval(j) % next_modulus == 0 and H.eval(j) % next_modulus == 0]
        modulus = next_modulus
    return roots


def euler_filter(E, M, B, H):
    for i in range(1, 16, 2):
        numerator = -E * int(B.eval(i))
        if numerator % 2:
            continue
        A8 = (numerator // 2) * pow(M, -1, 8) % 8
        sigma4 = -E * int(H.eval(i)) * pow(M, -1, 4) % 4
        if A8 % 2 == 0:
            continue
        if sigma4 % 2 and A8 != 1:
            continue
        if sigma4 == 2 and A8 % 4 != 1:
            continue
        return True
    return False


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def extra_input_card(E, u, d, M, B, H):
    A = -E*B.eval(u)/(2*M)
    sigma = -E*H.eval(u)/M
    return A.is_integer and A > 0 and A % 2 and sigma.is_integer and gcd(int(A),u*(u+d)) == 1


def valuation(n, ell):
    n = abs(int(n))
    assert n
    v = 0
    while n % ell == 0:
        v += 1
        n //= ell
    return v


def main():
    rectangular = [0, 0]  # even E, odd E
    first = {}
    before_euler = []
    final = []
    finite_cards = set()
    for E in range(1, 31):
        gaps = range(2, 20 if E % 2 else 12, 2)
        exponents = range(2, 60, 2) if E % 2 else range(1, 60)
        first[E] = []
        for d in gaps:
            g0 = {b: abs(geom(d,b)) for b in exponents}
            g1 = {a: abs(geom(-d,a)) for a in exponents}
            for a in exponents:
                for b in exponents:
                    rectangular[E % 2] += 1
                    if a == b and a % 2 and E % (d*d-1)**a:
                        continue
                    if simple_collision(E, a, b, g0[b], g1[a]):
                        continue
                    first[E].append((d,a,b))
                    if E % 4 == 0:
                        continue
                    M, B, H = coefficients(d,a,b)
                    factors = factorint(M // gcd(M,E))
                    for ell in factors:
                        for u in {int(ell), int(ell)-d}:
                            if u >= 3 and prime(u) and prime(u+d):
                                finite_cards.add((E,d,a,b,u))
                                assert not extra_input_card(E,u,d,M,B,H)
                    if B.LC() > 0:
                        assert all(c > 0 for c in B.shift(1).all_coeffs())
                        continue
                    if (-E*int(B.eval(1))) % 2:
                        continue
                    if any(not unit_roots(B,H,d,int(ell),int(v)) for ell,v in factors.items()):
                        continue
                    before_euler.append((E,d,a,b))
                    if euler_filter(E,M,B,H):
                        final.append((E,d,a,b))
    assert rectangular == [261075,113535]
    assert before_euler == [(6,2,1,1),(14,2,1,2),(18,2,1,1),
                            (30,2,1,1),(30,2,1,3),(30,4,1,1)]
    assert final == [(18,2,1,1),(30,4,1,1)]
    assert [(E,t) for E,t in first.items() if E % 2 and t] == [
        (7,[(2,2,2)]), (21,[(2,2,2)])]
    even_cards = [t for t in finite_cards if not t[0] % 2]
    odd_cards = [t for t in finite_cards if t[0] % 2]
    assert (len(even_cards), len(odd_cards)) == (36,3)
    print("even and odd rectangular cards", *rectangular)
    print("E | after simple collision and matched test | before Euler | final")
    for E, triples in first.items():
        print(E, len(triples), [t[1:] for t in before_euler if t[0] == E],
              [t[1:] for t in final if t[0] == E])
    print("odd preliminary survivors", [(E,t) for E,t in first.items() if E%2 and t])
    print("finite input-equals-obstruction cards (even, odd)", len(even_cards),len(odd_cards),
          sorted({(u,u+d) for E,d,a,b,u in finite_cards}), "passed", 0)
    for E,d,a,b in final:
        M,B,H = coefficients(d,a,b)
        print("surviving (E,d,a,b), required A and sigma(A)", (E,d,a,b),
              (-E*B.as_expr()/(2*M)).expand(), (-E*H.as_expr()/M).expand())
    for e in (1,3,5,7,9,11,17):
        M,B,H = coefficients(2,e,e)
        vB = valuation(B.eval(3),3)-valuation(M,3)
        vH = valuation(H.eval(3),3)-valuation(M,3)
        assert (vB,vH) == (-e,-1-valuation(e+1,3))
        print("matched input (3,5), (e,v3(B(3)/M),v3(H(3)/M))", (e,vB,vH))
    for ell,d in ((3,2),(3,8),(3,26),(5,24),(3,4),(3,10),(3,28),(5,26)):
        h = valuation(d*d-1,ell)
        checks = []
        for e in (1,3,5,7,9):
            M,B,H = coefficients(d,e,e)
            vB = valuation(B.eval(ell),ell)-valuation(M,ell)
            assert vB == -e*h
            checks.append(vB)
        print("input divides gap factor (ell,d,h), valuations at e=1,3,5,7,9",
              (ell,d,h),checks)


if __name__ == "__main__":
    main()
