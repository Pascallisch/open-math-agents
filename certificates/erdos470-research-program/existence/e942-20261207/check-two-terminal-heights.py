"""Exact integer certificate for two arbitrary fresh prime-power blocks."""
from math import gcd, prod


def prefix():
    mersenne = 2**607 - 1
    core = 317**4 * 631 * 22171 * mersenne
    supplier = 157 * 105 * core * 178**2 - 1
    squares = (supplier, 1013, 1163, 1181, 1193, 1217, 2351, 4081481)
    blocks = [(317, 4), (631, 1), (22171, 1), (mersenne, 1)]
    blocks.extend((p, 2) for p in squares)
    g = prod(p**e for p, e in blocks)
    sigma_g = prod((p**(e + 1) - 1) // (p - 1) for p, e in blocks)
    return 105 * g, 104 * sigma_g


def separator(c, b, denominator_limit):
    # A reduced fraction beyond the limit and close enough for a determinant bound.
    n, d = c, b
    u0, u, v0, v = 0, 1, 1, 0
    while d:
        h, rem = divmod(n, d)
        n, d = d, rem
        u0, u = u, h*u + u0
        v0, v = v, h*v + v0
        if v > 2 * denominator_limit:
            assert gcd(u, v) == 1
            assert 2 * denominator_limit * abs(c*v - b*u) < b
            return v
    raise ValueError("No separator certified")


def main():
    c, b = prefix()
    a = c - b
    assert 0 < 157 < b < c and gcd(b, c) == 1
    first = b // a + 1
    assert first == 130111113650 and first % 2 == 0
    base_upper = 1 + b*(first+1) // (a*first-b)
    assert base_upper == 54854150808665764997983 < 10**23
    d1 = 10**46
    v1 = separator(c, b, d1)
    small = 10*v1*d1
    d2 = small*10**23
    v2 = separator(c, b, d2)
    large = 6*v2*d2
    least = (-157 * pow(c, -1, b)) % b
    assert small*large < 10**328 < 10**668 <= least
    print("upper bounds: base", base_upper, "smaller power digits", len(str(small)),
          "larger power digits", len(str(large)), "product digits", len(str(small*large)))
    print("least allowed residue digits", len(str(least)))


if __name__ == "__main__":
    main()
