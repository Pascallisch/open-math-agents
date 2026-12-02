"""Exclude all tails with at most three primes strictly greater than the tenth."""
from collections import Counter
from itertools import combinations
from math import prod

from check_factor_bound import next_prime
from check_fifteen_25 import CORE, RETAINED, divisor_sum


def power_sum(p, exponent):
    return (p ** (exponent + 1) - 1) // (p - 1)


def exponent_patterns(length):
    """Every ordered list of at most three positive exponents adding to length."""
    if length == 0:
        yield ()
        return
    for groups in range(1, min(length, 3) + 1):
        for cuts in combinations(range(1, length), groups - 1):
            yield tuple(right - left
                        for left, right in zip((0,) + cuts, cuts + (length,)))


def check(x):
    counts = Counter()

    def visit(m, s, last, exponents):
        deficit = 2 * m - s
        if not exponents:
            assert -deficit != 10
            return
        if deficit <= 0:
            return
        a = exponents[0]
        if len(exponents) == 1:
            counts['terminal_prefixes'] += 1
            if a == 1:
                q, remainder = divmod(s - 10, deficit)
                if remainder:
                    return
            else:
                # Deficiency of mq and abundance of mq^a give S/D < q < 1+S/D.
                q = s // deficit + 1
            assert q <= last or s * power_sum(q, a) - 2 * m * q ** a != 10
            return

        # The next prime p exceeds S/D because mp is a proper deficient prefix.
        p = next_prime(max(last, s // deficit))
        remaining = sum(exponents)
        while s * (p + 1) ** remaining > 2 * m * p ** remaining:
            next_m = m * p ** a
            next_s = s * power_sum(p, a)
            if next_s < 2 * next_m:
                visit(next_m, next_s, p, exponents[1:])
            p = next_prime(p)

    for extra_copies in range(6):
        exponent = 1 + extra_copies
        m = prod(CORE) * x ** exponent
        s = divisor_sum(CORE) * power_sum(x, exponent)
        for pattern in exponent_patterns(5 - extra_copies):
            visit(m, s, x, pattern)
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for prefix in RETAINED:
        print(prefix[-1], dict(check(prefix[-1])))
