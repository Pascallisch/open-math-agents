from itertools import combinations
from math import gcd, prod


def sigma(factors):
    return prod((prime ** (power + 1) - 1) // (prime - 1)
                for prime, power in factors)


def integer(factors):
    return prod(prime ** power for prime, power in factors)


def outside(value, primes):
    value = abs(value)
    for prime in primes:
        while value % prime == 0:
            value //= prime
    return value


def check(label, p, e, q, f, rest, a, b, c, primes, expect_nondegenerate):
    u, v = p ** e, q ** f
    n = u * v * integer(rest)
    full_sigma = sigma([(p, e), (q, f), *rest])
    if a is None:
        # Choose a genuine positive slope with the specified shift on this N.
        a = c * pow(full_sigma, -1, n) % n
        b = (a * full_sigma - c) // n
    assert a > 0 and b > 0 and a * full_sigma == b * n + c

    kp = p * a * sigma([(q, f), *rest]) - b * (p - 1) * n // u
    kq = q * a * sigma([(p, e), *rest]) - b * (q - 1) * n // v
    common = gcd(kp, kq)
    A, B = kp // common, kq // common
    D = (p - 1) * (q - 1)
    C = c * D
    x, y = p * u, q * v
    U, V = (q - 1) * kp * u, (p - 1) * kq * v
    assert (x - 1) * U == D * (b * n + c * x)
    assert (y - 1) * V == D * (b * n + c * y)
    assert C * (x - y) % common == 0 and kp > 0 and kq > 0
    terms = (x * U, -U, -C * x, -y * V, V, C * y)
    assert sum(terms) == 0
    zeros = [indices for size in range(1, 6)
             for indices in combinations(range(6), size)
             if sum(terms[i] for i in indices) == 0]
    assert (not zeros) == expect_nondegenerate
    assert C % gcd(*terms) == 0
    assert outside(p * q * C, primes) == 1
    assert prod(outside(z, primes) for z in terms) == outside(kp * kq, primes) ** 2
    reduced = tuple(terms[i] // common for i in (0, 1, 3, 4))
    assert sum(reduced) == C * (x - y) // common
    assert prod(outside(z, primes) for z in reduced) == outside(A * B, primes) ** 2
    assert max(abs(z) for z in reduced) * common == max(x * U, y * V)
    print(f"{label}: N={n} slopes={a},{b},{c} gaps={kp},{kq} "
          f"gcd={common} ratio={A}/{B} proper_zero_subsums={len(zeros)}")


check("even weird 70", 5, 1, 7, 1, [(2, 1)], 1, 2, 4, {2, 3, 5, 7}, True)
check("common exterior prime 29", 3, 1, 5, 2, [], 7, 2, 718,
      {2, 3, 5, 19, 359}, True)
check("leading-pair cancellation", 2, 1, 3, 1, [], 12, 23, 6, {2, 3}, False)
check("three-term cancellation", 2, 1, 3, 1, [], 6, 11, 6, {2, 3}, False)
covered = {2, 3, 5, 7, 79, 157, 317, 631}
check("induced shift 157, T=947", 317, 4, 631, 1, [(947, 1)],
      None, None, 157, covered, True)
check("induced shift 157, T=1009^2", 317, 6, 631, 3, [(1009, 2)],
      None, None, 157, covered, True)
