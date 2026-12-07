"""Literal finite controls for the two-escape theorem. Python standard library."""
from itertools import product
from math import isqrt


def primes_through(limit):
    return [
        n for n in range(3, limit + 1, 2)
        if all(n % k for k in range(3, isqrt(n) + 1, 2))
    ]


def add_digits(bits, digits, weight):
    result = 0
    for digit in digits:
        result |= bits << (digit * weight)
    return result


def verify_interval(bits, start, end):
    width = end - start + 1
    assert width > 0 and (bits >> start) & ((1 << width) - 1) == (1 << width) - 1


def sigma_power(prime, exponent):
    return (prime ** (exponent + 1) - 1) // (prime - 1)


def divisors(factors):
    result = [1]
    for p, exponent in factors.items():
        result = [n * p ** k for n in result for k in range(exponent + 1)]
    return sorted(result)


def models():
    primes = primes_through(3000)
    for d in (2, 3):
        counts = [0, 0, 0]
        for a in range(7, 72, 2):
            s, S = a - d, 2 * a - d
            D = (*range(s + 1), *range(a, S + 1))
            one = add_digits(1, D, 1)
            for p in primes:
                if p < a + 2:
                    continue
                if 2 * a * (p - 1) <= (d * p - 2 * a) * p:
                    break
                two = add_digits(one, D, p)
                for q in primes:
                    if q <= p:
                        continue
                    if 2 * a * (p - 1) <= (d * p - 2 * a) * q:
                        break
                    T = S * (1 + p + q)
                    bits = add_digits(two, D, q)
                    verify_interval(bits, q, T - q)
                    assert (p - s) * q <= p * S
                    counts[0] += 1
                    # The whole available numerical lattice model for singletons
                    # uses [0,s] at the top pq row. Below q that row cannot contribute.
                    for u, v in product(range(1, 4), repeat=2):
                        B = S * sigma_power(p, u)
                        e = B * sigma_power(q, v) - 2 * a * p ** u * q ** v
                        delta = 2 * a * p ** u * q ** (v - 1) - B * sigma_power(q, v - 1)
                        if e <= 0 or delta <= 0:
                            continue
                        counts[1] += 1
                        assert e == B - q * delta
                        if e < q and not (two >> e) & 1:
                            counts[2] += 1
                            if d == 2:
                                t, r = divmod(e, p)
                                assert r == a - 1 and t >= 2 and t % 2 == 0
                                assert 2 * sigma_power(q, v) % p == 1
                            else:
                                assert (e, 6 * p ** u * q ** v % S) in (
                                    (a - 2, 1), (a - 1, S - 1)
                                )
        print("d, three-row intervals, first q crossings, low two-row omissions:", d, *counts)


def propagated_intervals():
    for a, d, p, q in [(7, 2, 11, 13), (17, 3, 19, 23)]:
        s, S = a - d, 2 * a - d
        D = (*range(s + 1), *range(a, S + 1))
        bits = add_digits(add_digits(add_digits(1, D, 1), D, p), D, q)
        for u in (1, 2):
            if u > 1:
                bits = add_digits(bits, D, p ** u)
            bits = add_digits(bits, range(s + 1), q * p ** u)
            total = S * sigma_power(p, u) + q * (S + s * (sigma_power(p, u) - 1))
            verify_interval(bits, q, total - q)
        print("literal propagated center at u=2:", a, d, p, q, q, total - q)


def actual_low_control():
    A, h, a, d, p, q = 315, 3, 105, 2, 107, 3691
    D = divisors({3: 2, 5: 1, 7: 1})
    bits = 1
    for coin in D[:-1]:
        bits |= bits << coin
    assert all((bits >> (h * t)) & 1 for t in range(a - d + 1))
    factors = {3: 2, 5: 1, 7: 1, p: 1, q: 1}
    N = A * p * q
    D_N = divisors(factors)
    E = sum(D_N) - 2 * N
    assert E == 954 and E // h == a - 1 + 2 * p
    assert 2 * (1 + q) % p == 1
    for t in factors:
        below = sum(z for z in D_N if (N // t) % z == 0)
        assert below < 2 * N // t
    assert all(x in D_N[:-1] for x in [35, 63, 107, 749])
    assert E == 35 + 63 + 107 + 749
    band = (*range(a - d + 1), *range(a, 2 * a - d + 1))
    assert (add_digits(add_digits(1, band, 1), band, p) >> (E // h)) & 1 == 0
    print("actual strict primitive low control:", N, "E =", E, "= 35+63+107+749")


def signs():
    a, p, q = 35, 43, 47
    S = 2 * a - 3
    e = S * (p + 1) * (q + 1) - 2 * a * p * q
    assert e == a - 1 and 6 * p * q % S == S - 1
    print("formal d=3 control:", a, p, q, e, "6V modulo S =", S - 1)


if __name__ == "__main__":
    models()
    propagated_intervals()
    actual_low_control()
    signs()
