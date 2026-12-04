"""Exact abundancy bound when 3 and all non-Fermat odd primes are absent from sigma."""

from fractions import Fraction
from math import isqrt, prod


LIMIT = 1_000_000
OUTPUTS = (2, 5, 17, 257, 65_537)
FERMAT_OUTPUTS = (2, 3, 5, 17, 257, 65_537)


def allowed(value, outputs=OUTPUTS):
    for factor in outputs:
        while value % factor == 0:
            value //= factor
    return value == 1


def is_prime(value):
    return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))


def small_shifts(outputs=OUTPUTS):
    shifts = {2}
    for factor in outputs:
        previous = tuple(shifts)
        for start in previous:
            value = start * factor
            while value <= LIMIT:
                shifts.add(value)
                value *= factor
    return sorted(shifts)


def upper_bound(outputs, mass, omitted_inputs=()):
    shifts = small_shifts(outputs)
    primes = [m-1 for m in shifts if is_prime(m-1)]
    cubic = [p for p in primes if allowed(p*p+1, outputs)]
    assert all(not allowed(p**4+1, outputs) for p in cubic)
    finite = prod(Fraction(sum(p**j for j in range(4)), p**3) if p in cubic
                  else Fraction(p+1, p) for p in primes if p not in omitted_inputs)
    unused = mass - sum(Fraction(1, m) for m in shifts)
    tail = Fraction(LIMIT+1, LIMIT) * unused
    assert 0 < tail < 1
    return len(shifts), len(primes), cubic, finite, tail


def main():
    # The next Fermat number is composite and the one after it exceeds LIMIT²+1.
    assert 2**32 + 1 == 641 * 6_700_417
    assert 2**64 + 1 > LIMIT**2 + 1
    shifts, primes, cubic, finite, tail = upper_bound(OUTPUTS, Fraction(4, 3))
    bound = finite / (1 - tail)
    assert (shifts, primes, cubic) == (261, 50, [3, 7])
    assert bound < Fraction(198071, 100000) < Fraction(103, 52)
    allowed_once = [r for r in range(3, 104, 2)
                    if is_prime(r) and r % 3 == 2 and allowed((r + 1) // 3)]
    assert allowed_once == [5, 11, 23, 29, 47, 59, 101]
    assert all(not allowed(r*r+1) for r in allowed_once)
    print("Small even shifts:", shifts, "prime predecessors:", primes)
    print("Cube-eligible bases and admissible single 3-bearing bases:", cubic, allowed_once)
    for name, value in (("finite product", finite), ("tail sum", tail), ("full bound", bound)):
        units = (value.numerator * 10**12 + value.denominator - 1) // value.denominator
        print(name, "<=", units, "/ 10^12")

    no_five = tuple(q for q in FERMAT_OUTPUTS if q != 5)
    for outputs, mass, omit, expected, target in (
            (FERMAT_OUTPUTS, Fraction(2), (3, 5), (976, 256, [3, 7]), Fraction(1963, 1000)),
            (no_five, Fraction(8, 5), (3,), (364, 100, []), Fraction(193, 100))):
        shifts, primes, cubic, finite, tail = upper_bound(outputs, mass, omit)
        assert (shifts, primes, cubic) == expected
        assert finite / (1-tail) < target < 2
        print("Omitted input primes", omit, "allowed small output primes", outputs,
              "finite counts", (shifts, primes, cubic), "index <", target)

    classes = ([5, 11, 17, 23], [5, 11, 23, 29, 41])
    for lower_primes in classes:
        assert all(not allowed(p*p+1, FERMAT_OUTPUTS) for p in lower_primes)
        extra = prod(Fraction(p+1, p) for p in lower_primes)
        assert bound * Fraction(27, 40) * extra < Fraction(194, 100)
    print("If 3 is absent from N, four 3-bearing primes or a 3-adic valuation <=5 give index <1.94.")


if __name__ == "__main__":
    main()
