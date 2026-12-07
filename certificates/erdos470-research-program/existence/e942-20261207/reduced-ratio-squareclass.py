from math import gcd, isqrt


def sigma(prime, exponent):
    return (prime ** (exponent + 1) - 1) // (prime - 1)


def primes_of(value):
    prime = 2
    while prime * prime <= value:
        if value % prime == 0:
            yield prime
            while value % prime == 0:
                value //= prime
        prime += 1
    if value > 1:
        yield value


def check(p, e, q, f, t, h, c, a=None, b=None):
    u, v, T = p ** e, q ** f, t ** h
    st = sigma(t, h)
    full_sigma = sigma(p, e) * sigma(q, f) * st
    n = u * v * T
    if a is None:
        a = c * pow(full_sigma, -1, n) % n
        b = (a * full_sigma - c) // n
    assert a > 0 and b > 0 and a * full_sigma == b * n + c
    kp = p * a * sigma(q, f) * st - b * (p - 1) * v * T
    kq = q * a * sigma(p, e) * st - b * (q - 1) * u * T
    D = (p - 1) * (q - 1)
    delta = p * q * a * st - b * D * T
    assert kp * kq - c * delta == a * b * T * st
    g = gcd(kp, kq)
    field = D * p ** (e % 2) * q ** (f % 2) * (kp // g) * (kq // g)
    tested = []
    for ell in primes_of(st):
        if gcd(ell, 2 * b * D * n) != 1:
            continue
        assert (kp + b * (p - 1) * v * T) % ell == 0
        assert (kq + b * (q - 1) * u * T) % ell == 0
        assert pow(field, (ell - 1) // 2, ell) == 1
        tested.append(ell)
    print(f"marks={p}^{e},{q}^{f} T={t}^{h} shift={c} split_output_primes={tested}")
    return len(tested)


check(5, 1, 7, 1, 2, 1, 4, a=1, b=2)
tests = [check(317, 4, 631, 1, 1061, 1, 157),
         check(317, 6, 631, 3, 1009, 2, 157),
         check(317, 4, 631, 4, 1051, 1, 157)]
assert sum(tests) >= 3

D = 316 * 630
for s in (0, 1):
    for R, d, equal in ((2, 157, True), (158, 12403, True),
                        (2, 12403, False), (158, 157, False), (2, 17, False)):
        ratio_field = D * 631 ** s * R
        double_field = 3906945 * 631 ** s * d
        product = ratio_field * double_field
        assert (isqrt(product) ** 2 == product) == equal
print("Both parities: coincident pairs (2,157) and (158,12403); "
      "three contrasting pairs have distinct fields.")
