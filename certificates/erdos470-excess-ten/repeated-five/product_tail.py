"""Fixed-power replay for fourteen cofactor primes, with certified factorization."""

from bisect import bisect_left
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

from flint import fmpz

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fixed import cap, primes


def product_progression(n, modulus):
    """All tail products T satisfy 2n T = -10 modulo modulus."""
    common = gcd(2 * n, modulus)
    assert 10 % common == 0
    step = modulus // common
    return -(10 // common) * pow(2 * n // common, -1, step) % step, step


def search_divisors(s, d, low, high, counts):
    """Enumerate the small divisors of the reduced two-prime hyperbola."""
    common = gcd(s, d)
    assert 10 % common == 0
    a, b, e = s // common, d // common, 10 // common
    value = a * (a + b) - b * e
    factors = [(int(p), int(k)) for p, k in fmpz(value).factor()]
    assert all(k > 0 and fmpz(p).is_prime() for p, k in factors)
    assert prod(p**k for p, k in factors) == value
    limit = b * high - a
    divisors = [1]
    for prime, exponent in factors:
        previous = list(divisors)
        for j in range(1, exponent + 1):
            power = prime**j
            divisors.extend(v * power for v in previous if v * power <= limit)
    counts["certified factorizations"] += 1
    for v in divisors:
        p, remainder = divmod(v + a, b)
        if remainder or not low <= p <= high:
            continue
        q, remainder = divmod(value // v + a, b)
        if remainder == 0 and q > p:
            raise ArithmeticError(("integer pair", p, q))


def check_pair(n, s, last, counts):
    d = 2 * n - s
    value = s * (2 * n) - 10 * d
    if value <= 0:
        return
    low = max(last + 1, s // d + 1)
    high = (s + isqrt(value - 1)) // d
    if high < low:
        return

    def product_at(p):
        return p * (s * (p + 1) - 10) // (d * p - s)

    residue, step = product_progression(n, 4 * s)
    lower_product = product_at(high)
    first = lower_product + (residue - lower_product) % step
    if high - low > 20_000 and (product_at(low) - first) // step > 20_000:
        search_divisors(s, d, low, high, counts)
        return
    while low <= high:
        last_product = product_at(low)
        if last_product < first:
            return
        if (last_product - first) // step <= high - low:
            for product in range(first, last_product + 1, step):
                counts["product checks"] += 1
                total, remainder = divmod(d * product + 10, s)
                assert remainder == 0
                delta = (total - 1)**2 - 4 * product
                if delta <= 0:
                    continue
                root = isqrt(delta)
                if root**2 == delta and (total - 1 - root) % 2 == 0:
                    p = (total - 1 - root) // 2
                    if low <= p <= high:
                        raise ArithmeticError(("integer pair", p, product // p))
            return
        counts["direct checks"] += 1
        q, remainder = divmod(s * (low + 1) - 10, d * low - s)
        if remainder == 0 and q > low:
            raise ArithmeticError(("integer pair", low, q))
        low += 1


def check(n, s, last, remaining, counts):
    counts["states"] += 1
    deficit = 2 * n - s
    assert deficit > 0
    if 10 % gcd(2 * n, (1 << remaining) * s):
        return
    if remaining == 2:
        check_pair(n, s, last, counts)
        return
    start = bisect_left(primes, max(last + 1, s // deficit + 1))
    def eligible(p):
        return 10 % gcd(2 * n * p, (1 << (remaining - 1)) * s * (p + 1)) == 0

    minima = []
    for j in range(start, len(primes)):
        p = primes[j]
        if eligible(p):
            minima.append(p)
            if len(minima) == remaining:
                break
    if len(minima) != remaining:
        raise ArithmeticError("prime table too small")
    lower_product = prod(minima)
    if s * prod(p + 1 for p in minima) <= 2 * n * lower_product:
        return
    k = prod(minima[:-1])
    jprod = prod(p + 1 for p in minima[:-1])
    gap = 2 * n * k - s * jprod
    if gap > 0:
        upper_product = k * (s * jprod - 10) // gap
        residue, step = product_progression(n, (1 << remaining) * s)
        if lower_product + (residue - lower_product) % step > upper_product:
            counts["product prunes"] += 1
            return
    for j in range(start, len(primes)):
        p = primes[j]
        if s * (p + 1)**remaining <= 2 * n * p**remaining:
            return
        if eligible(p):
            check(n * p, s * (p + 1), p, remaining - 1, counts)
    raise ArithmeticError("prime table too small for complete search")


def run(width):
    assert width >= 2
    bound = cap(1, 1, 5, width)
    print("bound", width, bound, flush=True)
    x, a, counts = 25, 2, Counter()
    while x <= bound:
        check(x, (5 * x - 1) // 4, 5, width, counts)
        print("done", a, dict(counts), flush=True)
        x *= 5
        a += 1
    print(width, "X cap", bound, "largest exponent", a - 1, dict(counts), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    for width in map(int, sys.argv[1:]):
        run(width)
