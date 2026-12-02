"""Construct distinct-tail and repeated-tail solutions for sample moduli."""
from math import gcd, isqrt, prod


M = 139013220150805
S = 278026164633600
FACTORS = ((2, 7), (3, 4), (5, 2), (7, 2), (11, 2), (13, 1),
           (17, 1), (19, 1), (23, 1), (29, 1), (47, 1), (53, 1),
           (61, 1), (211, 1))


def construct(a, b, prime, exponent, repeated):
    modulus = prime**exponent
    for x in range(1, min(7, prime)):
        f = x*x + x + 1 if repeated else (x + 1)**2
        numerator = b*f - 1
        denominator = a*x*x - b*f
        if numerator % prime and denominator % prime:
            y = numerator * pow(denominator, -1, modulus) % modulus
            assert gcd(x*y, modulus) == 1
            assert (b*f*(y + 1) - a*x*x*y - 1) % modulus == 0
            return x, y
    raise AssertionError((a, b, prime, exponent, repeated))


def crt(residues):
    modulus = prod(m for _, m in residues)
    return sum(r*(modulus//m)*pow(modulus//m, -1, m) for r, m in residues) % modulus


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    successes = failed_gcd = 0
    for p in range(1008563, 1010000, 2):
        if any(p % d == 0 for d in range(3, isqrt(p) + 1, 2)):
            continue
        a, b = M*p//5, S*(p + 1)//10
        common = gcd(a, b)
        if common != 1:
            assert a % common == b % common == 0 and 1 % common
            failed_gcd += 1
            continue
        moduli = FACTORS + ((p, 2),)
        h = prod(prime**k for prime, k in moduli)
        for repeated in (False, True):
            xy = [construct(a, b, prime, k, repeated) for prime, k in moduli]
            x, y = (crt([(pair[i], prime**k) for pair, (prime, k) in zip(xy, moduli)])
                    for i in (0, 1))
            f = x*x + x + 1 if repeated else (x + 1)**2
            assert gcd(x*y, h) == 1
            assert (b*f*(y + 1) - a*x*x*y - 1) % h == 0
        successes += 1
    print(successes, "admissible primes checked in both patterns")
    print(failed_gcd, "primes ruled out by the gcd")


if __name__ == "__main__":
    main()
