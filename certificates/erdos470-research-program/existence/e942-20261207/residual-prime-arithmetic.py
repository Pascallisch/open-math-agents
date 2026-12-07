"""Verify the four exact E942 residual controls with standard-library arithmetic."""

import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "residual-prime-parameters.json").read_text())
P, QMARK = 317, 631
C = 157
LOCAL = 128 * 105 * 13 * C * P**5 * QMARK**2


def prime_certificate(n, exponent=0, witness=0):
    if exponent == 0:
        assert 2 <= n < 10**8
        assert all(n % divisor for divisor in range(2, isqrt(n) + 1))
        return
    power = 17**exponent
    assert n % power == 1 and 1 < witness < n
    assert pow(witness, n - 1, n) == 1
    assert gcd(pow(witness, (n - 1) // 17, n) - 1, n) == 1
    if power**2 > n:
        return
    assert power**3 > 8 * n
    product, total = divmod((n - 1) // power, power)
    discriminant = total**2 - 4 * product
    assert discriminant < 0 or isqrt(discriminant)**2 != discriminant


def block_sigma(base, exponent):
    return sum(base**i for i in range(exponent + 1))


def valuation(n, prime):
    assert n > 0
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def affine_terminal(a, b, shift):
    deficit = b - a
    assert deficit > 0
    singleton, remainder = divmod(a - shift, deficit)
    repeated, coefficient = divmod(b, deficit)
    return singleton, remainder, repeated, coefficient


def check_pair(case):
    size = case["digits_Q"]
    initial = DATA["initial_prime_powers"]
    squares = DATA["square_prime_certificates"][:case["squares"]]
    factors = dict(initial)
    h = prod(p**e for p, e in initial)
    sigma_h = prod(block_sigma(p, e) for p, e in initial)
    for z, exponent, witness in squares:
        prime_certificate(z, exponent, witness)
        a, deficit = 104 * sigma_h, 105 * h - 104 * sigma_h
        assert z not in factors and z > 942 and deficit > 0
        assert deficit * z**2 > a * (z + 1)
        h *= z**2
        sigma_h *= z**2 + z + 1
        factors[z] = 2
    a, b = 104 * sigma_h, 105 * h
    deficit = b - a
    root, remainder, repeated, coefficient = affine_terminal(a, b, C)
    assert gcd(a - C, deficit) == 1 and 0 < remainder < deficit
    assert coefficient > 0 and (deficit + C) % coefficient != 0
    assert gcd(h, sigma_h) == gcd(sigma_h, 105 * C) == 1
    marks_sigma = block_sigma(P, 4) * block_sigma(QMARK, 1)
    denominator = 104 * marks_sigma
    modulus = LOCAL if size == 752 else lcm(LOCAL, denominator)
    assert gcd(deficit * (a - C), modulus) == 1
    residue = (a - C) * pow(deficit, -1, modulus) % modulus
    print(f"Q digits {size}, core digits {len(str(h))}, full blocks {len(factors) + 1}")
    print(f"singleton crossing floor {root}")
    print(f"terminal residue {residue} modulo {modulus}; mark denominator {denominator}")
    print(f"singleton remainder nonzero, gcd(A-157,d) 1; repeated base {repeated}")
    print("repeated coefficient does not divide d+157")
    for sign, column in [(1, "positive_F_terminal"), (-1, "negative_F_terminal")]:
        z, exponent, witness = case[column]
        prime_certificate(z, exponent, witness)
        assert z not in factors and z > 942 and z % modulus == residue
        q = h * z
        sigma = sigma_h * (z + 1)
        cofactor = q // (P**4 * QMARK)
        genuine_sigma = sigma // marks_sigma
        assert q == P**4 * QMARK * cofactor
        assert sigma == marks_sigma * genuine_sigma
        assert gcd(q, sigma) == gcd(sigma, 105 * C) == gcd(q, 315) == 1
        f = 104 * sigma - 105 * q - C
        e = 624 * sigma - 2 * 315 * q
        assert len(str(q)) == size and sign * f > 0 and sign * e > 0
        assert f == a - C - deficit * z and f % modulus == 0
        assert e == 6 * (f + C) and gcd(315 * q, e) == 3
        digits = len(str(q // abs(f))) - 1
        assert digits == (171 if size == 752 else 253)
        assert abs(f) * 10**digits < q
        raw = []
        for p, height in [(P, 4), (QMARK, 1)]:
            outside = sigma // block_sigma(p, height)
            gap = p * 104 * outside - 105 * (p - 1) * (q // p**height)
            assert gap > 0 and gap % p != 0
            assert gap * p**height == 104 * outside + (C + f) * (p - 1)
            assert valuation(104 * outside + C * (p - 1), p) == height
            raw.append(gap)
        g = gcd(*raw)
        numerator, divisor = (k // g for k in raw)
        delta = P * QMARK * 104 * genuine_sigma - 105 * 316 * 630 * cofactor
        assert delta > 0 and valuation(delta, 2) == 3
        n1 = delta // 8
        eta = numerator * n1 * pow(divisor, -1, 1365) % 1365
        assert eta % 39 == 2 and eta % 5 in {1, 4} and eta % 7 in {5, 6}
        forced, rem = divmod(105 * q + C, denominator)
        assert rem == ({1: 7639619176384, -1: 625885379771392}[sign] if size == 752 else 0)
        n = 315 * q
        low = [i for i in range(1, 943) if n % i == 0]
        subset = 1
        for value in low:
            subset |= subset << value
        assert subset & (1 << 942) == 0
        print(f"sign {sign:+}, terminal {z}")
        print(f"Q = {q}")
        print(f"F = {f}")
        print(f"E(315Q) = {e}")
        print(f"|F|/Q < 10^-{digits}; recovered mark valuations (4,1); 942 absent")
        print(f"reduced true gap digits {len(str(numerator))},{len(str(divisor))}; "
              f"eta mod 39,5,7 = {eta % 39},{eta % 5},{eta % 7}")
        print(f"cofactor progression remainder = {rem}")
        if rem == 0:
            assert genuine_sigma - forced == f // denominator
            assert genuine_sigma % (z + 1) == 0 and gcd(forced, z + 1) == 2
            assert gcd(b - C, z + 1) == gcd(denominator * forced, z + 1)
            print("gcd(forced sigma(T),z+1) = 2; true sigma(T) is a multiple of z+1")
        print()


for prime, height in DATA["initial_prime_powers"]:
    prime_certificate(prime)
assert affine_terminal(18, 20, 4)[:2] == (7, 0)  # 70 = 10 * 7
assert affine_terminal(111, 122, 1)[2:] == (11, 1)
assert 111 * block_sigma(11, 2) == 122 * 11**2 + 1
for pair in DATA["pairs"]:
    check_pair(pair)
