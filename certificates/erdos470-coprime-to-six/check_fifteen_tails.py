"""Classify the surviving excess-10 suffixes after the ninth prime is 29 or 31."""
from collections import Counter
from math import gcd, isqrt, prod

from check_factor_bound import integer_pairs, next_prime
from check_fifteen_25 import divisor_sum
from check_fifteen_25_suffix import power_sum, primes_between
from check_fifteen_deficits import patterns


RETAINED_PATTERNS = {(1, 1, 1, 1), (1, 1, 2), (1, 2, 1)}


def check_tail(m, s, last, exponents, counts, required_head=None):
    if required_head == () and exponents in RETAINED_PATTERNS:
        counts['retained_patterns'] += 1
        return
    deficit = 2 * m - s
    if not exponents:
        assert deficit != -10
        return
    if deficit <= 0 or 10 % gcd(2 * m, s):
        return
    exponent = exponents[0]
    if len(exponents) == 1:
        if exponent == 1:
            q, rest = divmod(s - 10, deficit)
            if rest:
                return
        else:
            # The proper divisor mq is deficient, and mq^a is abundant.
            q = s // deficit + 1
        assert q <= last or s * power_sum(q, exponent) - 2 * m * q ** exponent != 10
        counts['terminal_powers'] += 1
        return

    low = max(last, s // deficit) + 1
    if exponents == (1, 1):
        high = (s + isqrt(s * (s + deficit) - 1)) // deficit
        if low <= high:
            assert not any(integer_pairs(s, deficit, low, high, 10))
            counts['terminal_pair_ranges'] += 1
        return
    remaining = sum(exponents)
    high = 2 * remaining * m // deficit
    for p in primes_between(low, high):
        if s * (p + 1) ** remaining <= 2 * m * p ** remaining:
            break
        next_head = None
        if required_head and (p, exponent) == required_head[0]:
            next_head = required_head[1:]
        check_tail(m * p ** exponent, s * power_sum(p, exponent), p,
                   exponents[1:], counts, next_head)


def verify(ninth):
    prefix = (5, 7, 11, 13, 13, 17, 19, 23, ninth)
    counts = Counter()
    for extra in range(7):
        factors = prefix + (ninth,) * extra
        m, s = prod(factors), divisor_sum(factors)
        for exponents in patterns(6 - extra):
            head = ((47, 1), (211, 1)) if ninth == 29 and extra == 0 else None
            check_tail(m, s, ninth, exponents, counts, head)
    expected = len(RETAINED_PATTERNS) if ninth == 29 else 0
    assert counts['retained_patterns'] == expected
    return counts


def check_size_bound():
    prefix = (5, 7, 11, 13, 13, 17, 19, 23, 29, 47, 211)
    m, s = prod(prefix), divisor_sum(prefix)
    deficit = 2 * m - s
    assert (m, s, deficit) == (139013220150805, 278026164633600, 275668010)
    assert next_prime(s // deficit) == 1008563
    lower_bound = 2048 * m * s ** 4 // (27 * (deficit + 10) ** 4)
    assert lower_bound == 10909866057805143438075392626475753721366
    assert lower_bound > 10 ** 40


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_size_bound()
    for ninth in (29, 31):
        print(ninth, dict(verify(ninth)), flush=True)
