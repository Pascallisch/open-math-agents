"""Check all five-factor tails of the three retained excess-10 prefixes."""
from collections import Counter
from itertools import combinations, compress
from math import gcd, isqrt, prod

from check_factor_bound import integer_pairs, next_prime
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


def primes_between(low, high):
    """Segmented sieve including both endpoints."""
    if high < low:
        return
    flags = bytearray([1]) * (high - low + 1)
    p = 2
    while p * p <= high:
        first = max(p * p, ((low + p - 1) // p) * p)
        if first <= high:
            flags[first - low::p] = bytes((high - first) // p + 1)
        p = next_prime(p)
    yield from compress(range(low, high + 1), flags)


def check_five_distinct(x, wide, seen):
    counts = Counter()

    def search(m, s, last, remaining):
        deficit = 2 * m - s
        if deficit <= 0 or 10 % gcd(2 * m, s):
            return
        low = max(last, s // deficit) + 1
        if remaining == 2:
            high = (s + isqrt(s * (s + deficit) - 1)) // deficit
            if low <= high:
                if (s, deficit) in wide:
                    seen.add((s, deficit))
                    counts['factored_pair_ranges'] += 1
                else:
                    assert not any(integer_pairs(s, deficit, low, high, 10))
                    counts['distinct_pair_ranges'] += 1
            return
        # Bernoulli gives p+1 < 2*r*m/D.
        high = 2 * remaining * m // deficit
        for p in primes_between(low, high):
            if s * (p + 1) ** remaining <= 2 * m * p ** remaining:
                break
            search(m * p, s * (p + 1), p, remaining - 1)

    search(prod(CORE) * x, divisor_sum(CORE) * (x + 1), x, 5)
    return counts


def check_one_repetition(x):
    counts = Counter()

    def search(m, s, last, pattern, mixed=False):
        deficit = 2 * m - s
        if deficit <= 0 or 10 % gcd(2 * m, s):
            return
        low = max(last, s // deficit) + 1
        if not mixed and pattern == (1, 1):
            high = (s + isqrt(s * (s + deficit) - 1)) // deficit
            if low <= high:
                assert not any(integer_pairs(s, deficit, low, high, 10))
                counts['terminal_pair_ranges'] += 1
            return
        if mixed and not pattern:
            # Two distinct primes remain. Either one of them occurs twice.
            # Their abundancy product is bounded by (p/(p-1))^2.
            high = 1 + 4 * m // deficit
            for p in primes_between(low, high):
                new_sigma = s * (p + 1)
                new_deficit = deficit * p - s
                twice_sigma = new_sigma * p + s
                twice_deficit = new_deficit * p - s
                if twice_deficit > 0:
                    q, rest = divmod(twice_sigma - 10, twice_deficit)
                    assert rest or q <= p
                q = new_sigma // new_deficit + 1
                assert q <= p or (new_deficit * q - new_sigma) * q != new_sigma - 10
                counts['mixed_pair_primes'] += 1
            return

        exponent = pattern[0]
        remaining = sum(pattern) + (3 if mixed else 0)
        p = next_prime(low - 1)
        while s * (p + 1) ** remaining > 2 * m * p ** remaining:
            search(m * p ** exponent, s * power_sum(p, exponent), p, pattern[1:], mixed)
            p = next_prime(p)

    core, core_sigma = prod(CORE), divisor_sum(CORE)
    search(core * x ** 2, core_sigma * power_sum(x, 2), x, (1, 1, 1, 1))
    for pattern in ((2, 1, 1, 1), (1, 2, 1, 1)):
        search(core * x, core_sigma * (x + 1), x, pattern)
    search(core * x, core_sigma * (x + 1), x, (1, 1), mixed=True)
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    from check_fifteen_25_wide import certified_pair_ranges

    wide = certified_pair_ranges()
    seen = set()
    for prefix in RETAINED:
        print(prefix[-1], dict(check(prefix[-1])), dict(check_one_repetition(prefix[-1])), dict(check_five_distinct(prefix[-1], wide, seen)), flush=True)
    assert wide == seen
