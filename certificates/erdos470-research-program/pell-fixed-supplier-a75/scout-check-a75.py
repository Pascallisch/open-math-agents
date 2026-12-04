"""Rebuild A-75 at one supplier prime from the defining continued fraction."""

from math import isqrt, prod


U0 = 21_339_984
T = U0 * U0 - 5
P = 292_622_413
A75_INDEX = int(
    "553194375463516388456135837239517349512618537743469923024173110424008088460195768471"
    "567044307439159174186768994707113157026557356171449447283725862381832695173915200901"
    "23133541376653745765107712319045146126563653348584596151363317108704749780823842"
)


def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def product(z, w):
    a, b = z
    c, d = w
    return (a * c + T * b * d) % P, (a * d + b * c) % P


def power(z, n):
    result = (1, 0)
    while n:
        if n & 1:
            result = product(result, z)
        z = product(z, z)
        n //= 2
    return result


def positive_unit():
    root = isqrt(T)
    m, den, quotient = 0, 1, root
    hprev, h = 0, 1
    kprev, k = 1, 0
    count = 0
    while True:
        hprev, h = h, (quotient * h + hprev) % P
        kprev, k = k, (quotient * k + kprev) % P
        count += 1
        m = den * quotient - m
        den = (T - m * m) // den
        if den == 1:
            return count, (h, k)
        quotient = (root + m) // den


def main():
    factors = [(2, 2), (3, 1), (29, 1), (41, 1), (20509, 1)]
    assert prime(P) and all(prime(q) for q, _ in factors)
    assert prod(q**e for q, e in factors) == P - 1
    assert max(q**e for q, e in factors) <= 10_000_001
    assert pow(T, (P - 1) // 2, P) == 1
    count, eta = positive_unit()
    assert count == 36_606_346 and eta == (191_814_286, 121_670_018)
    assert (eta[0]**2 - T * eta[1]**2) % P == 1
    assert power(eta, P - 1) == (1, 0)
    assert all(power(eta, (P - 1) // q) != (1, 0) for q, _ in factors)
    residue = A75_INDEX % (P - 1)
    point = product((U0, 1), power(eta, residue))
    assert residue == 125_051_886 and point == (P - 1, 85_053_678)
    assert ((P - 1)**2 - 5) % T != 0
    print("seed", U0, "t", T, "prime", P, "Legendre(t,p)", 1)
    print("period factors", factors, "unit order", P - 1)
    print("continued-fraction terms", count, "unit mod p", eta)
    print("A-75 index mod (p-1)", residue, "(U,y) mod p", point)
    print("((p-1)^2-5) mod t", ((P - 1)**2 - 5) % T)
    print("All indices in A-75 have a proper factor p of U+1.")


if __name__ == "__main__":
    main()
