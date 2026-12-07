from fractions import Fraction
from itertools import combinations
from math import gcd, prod


def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def sigma(factors):
    return prod((p ** (e + 1) - 1) // (p - 1) for p, e in factors.items())


def outside(n, primes):
    n = abs(n)
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def check(factors, forced_W=None):
    n = prod(p ** e for p, e in factors.items())
    sig = sigma(factors)
    if forced_W is None:
        a, b, c = 1, 2, sig - 2 * n
    else:
        h, k = forced_W.as_integer_ratio()
        a, b, c = h * n, (h - k) * sig, k * n * sig
    assert b > 0 and c > 0 and a * sig == b * n + c
    W = Fraction(a * sig, c)
    zero_pairs = []
    for p, q in combinations((p for p in factors if p % 2), 2):
        u, v = p ** factors[p], q ** factors[q]
        x, y = p * u, q * v
        D = (p - 1) * (q - 1)
        fx, fy = 1 + W / (x - 1), 1 + W / (y - 1)
        row = [x * fx, -fx, -x, -y * fy, fy, y]
        zeros = sum(sum(row[i] for i in idx) == 0 for size in range(1, 6)
                    for idx in combinations(range(6), size))
        intersections = {x, fx, x + fx} & {y, fy, y + fy}
        assert (zeros > 0) == bool(intersections)
        if zeros:
            assert val(c, p) == val(b * n, p) and val(c, q) == val(b * n, q)
            zero_pairs.append((p, q))
        integers = [c * D * term for term in row]
        assert all(t.denominator == 1 for t in integers)
        integers = [t.numerator for t in integers]
        kp = p * a * sigma({l: h for l, h in factors.items() if l != p}) - b * (p - 1) * n // u
        kq = q * a * sigma({l: h for l, h in factors.items() if l != q}) - b * (q - 1) * n // v
        tprod = prod(abs(t) for t in integers)
        assert tprod == (c * D ** 2 * p * q * u ** 2 * v ** 2 * kp * kq) ** 2
        if forced_W is not None:
            continue
        Lp = c + 2 * n // p - sigma({**factors, p: factors[p] - 1})
        Lq = c + 2 * n // q - sigma({**factors, q: factors[q] - 1})
        g = gcd(Lp, Lq)
        assert u * kp == p * Lp and v * kq == q * Lq
        assert D * gcd(2 * n, c) % gcd(*integers) == 0
        assert tprod == (c * Lp * Lq * u * v * (p * q) ** 2 * D ** 2) ** 2
        four = [integers[i] // g for i in (0, 1, 3, 4)]
        assert sum(four) == c * D * (x - y) // g
        for S in [set(), {2, 3}, {2, 3, 5, 7, 11}]:
            Z = outside(Lp * Lq // g ** 2, S)
            assert prod(outside(t, S) for t in four) == Z ** 2 * outside(D ** 2 * (p * q) ** 3 * u * v, S)
    print(f"N={n} W={W} actual_abundancy_equation={forced_W is None} zero_pairs={zero_pairs}")


for factors in [{2: 1, 5: 1, 7: 1}, {3: 3, 5: 1, 7: 1}, {3: 2, 5: 2, 7: 1}]:
    check(factors)
for W in [Fraction(24 * 48), Fraction(24 * (49 - 25 - 1)),
          Fraction(49 * 24 * 48, 49 - 25)]:
    check({5: 1, 7: 1}, W)
