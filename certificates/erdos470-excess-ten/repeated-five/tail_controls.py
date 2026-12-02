"""Construct exact two-prime equations and verify both terminal methods recover them."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product_tail import check_pair, search_divisors
from free_tail import integer_pairs


def planted_cases():
    primes = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    for i, p in enumerate(primes):
        for q in primes[i + 1:]:
            period = (p + 1) * (q + 1) // 2
            if gcd(p * q, period) != 1:
                continue
            for multiplier in (1, 5):
                n = (-5 * pow(p * q, -1, period)) % period + multiplier * period
                s, remainder = divmod(2 * n * p * q + 10, (p + 1) * (q + 1))
                d = 2 * n - s
                assert remainder == 0 and d * p > s
                yield n, s, d, p, q


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    total = 0
    for n, s, d, p, q in planted_cases():
        assert list(integer_pairs(s, d, p, p, 10)) == [(p, q)]
        try:
            search_divisors(s, d, p, p, Counter())
        except ArithmeticError as hit:
            assert hit.args == (("integer pair", p, q),)
        else:
            raise AssertionError("missed the planted pair in the factor search")

        try:
            check_pair(n, s, p - 1, Counter())
        except ArithmeticError as hit:
            _, a, b = hit.args[0]
            assert p <= a < b and d * a * b == s * (a + b + 1) - 10
        else:
            raise AssertionError("missed a planted pair in the product search")
        total += 1
    print("Verified two-prime test equations:", total)
