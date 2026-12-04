"""Check the fixed-core common-order lists and the quadratic-character filter."""
from math import gcd, isqrt, prod


def factor(n):
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors[n] = 1
    return factors


def verify_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def geometric_mod(base, count, modulus):
    # The numerator is an exact multiple of base-1. Reducing modulo
    # (base-1)*modulus first preserves its quotient modulo modulus.
    upper = (base - 1) * modulus
    return ((pow(base, count, upper) - 1) // (base - 1)) % modulus


def character(value):
    if gcd(33, value) != 1:
        return 0
    sign = 1 if value % 4 == 1 else -1
    sign *= 1 if value % 3 == 1 else -1
    sign *= 1 if value % 11 in (1, 3, 4, 5, 9) else -1
    return sign


def check_core(b):
    core = 3**13 * 5**b
    sigma = (3**14 - 1) // 2 * ((5**(b + 1) - 1) // 4)
    assert sigma < 2 * core
    terms = [2 * core + 22, 2 * core + 22 - sigma, 22, sigma - 22]
    factorizations = [factor(n) for n in terms]
    for n, row in zip(terms, factorizations):
        assert prod(p**e for p, e in row.items()) == n
        assert all(verify_prime(p) for p in row)
    absent = sorted((factorizations[0].keys() | factorizations[1].keys()) - {2})
    present = sorted(p for p in factorizations[2].keys() | factorizations[3].keys() if p > 22)
    first_sums = {p: geometric_mod(p, p, 132) for p in present}
    surviving = [p for p in present if character(first_sums[p]) == 1]
    ell, inert = 1719611, 288894649
    if ell in surviving:
        assert verify_prime(ell) and verify_prime(inert) and inert == 168 * ell + 1
        assert ell % inert != 1 and pow(ell, ell, inert) == 1
        assert pow(-33, (inert - 1) // 2, inert) == inert - 1
        surviving.remove(ell)
    print("b", b, "core", core, "sigma", sigma, "four factorizations", factorizations)
    print("absent", absent, "present, geometric sum mod 132", first_sums,
          "remaining before the Pell test", surviving)
    return absent, surviving


def small_controls():
    for p in (3, 5, 7, 23, 29, 31):
        for length in range(1, 81):
            direct = sum(p**j for j in range(length)) % 132
            assert geometric_mod(p, length, 132) == direct
    for p in (3, 5, 7, 11, 13, 17):
        for q in (3, 5, 7, 11, 13, 17, 19):
            for j in (1, 2):
                exponent = p**j - 1
                assert pow(q, exponent, p) == (0 if q == p else 1)
                expected = 0 if q % p == 1 else 1
                assert sum(pow(q, i, p) for i in range(exponent + 1)) % p == expected
    for p in range(3, 3000, 2):
        if verify_prime(p):
            sign = 0 if 33 % p == 0 else (1 if pow(-33, (p - 1) // 2, p) == 1 else -1)
            assert character(p % 132) == sign


if __name__ == "__main__":
    small_controls()
    assert check_core(6) == ([3, 7, 103, 139991, 254196907], [])
    assert check_core(12) == ([3, 7, 11, 839, 2731, 11247367, 33138005591], [4462921])
