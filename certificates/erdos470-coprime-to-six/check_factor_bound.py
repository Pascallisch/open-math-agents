"""Verify the fourteen-factor exclusion and the prefix criterion in README.md.

Run python3 check_factor_bound.py in the same directory as check_twelve.py.
The prefix criterion covers all continuations starting with a new prime.
A continuation that repeats the current largest prime is visited separately.
"""

from collections import Counter
from functools import lru_cache
from itertools import groupby
from math import gcd, isqrt, prod

from check_twelve import adjoin, covered_by_fang, next_prime


def divisors(factors):
    values = [1]
    for p, group in groupby(factors):
        powers = [p**i for i in range(1 + len(list(group)))]
        values = [d * power for d in values for power in powers]
    return sorted(values)


def restore_prime_power(core, prime, exponent, margin, gap):
    """Extend a profile on all proper divisors of the core to the enlarged core."""
    core_value = prod(core)
    sigma = prod(sum(p**j for j in range(1 + len(list(block)))) for p, block in groupby(core))
    base_total = sigma - core_value
    total = base_total
    power = 1
    for _ in range(exponent):
        power *= prime
        if power * gap > total - 2 * margin + 1:
            return False
        total += power * base_total
    # The scaled proper-divisor lists omitted the core itself at every
    # exponent. Restore it at exponents 0 through exponent-1.
    entry = core_value
    for _ in range(exponent):
        if entry > total - 2 * margin + 1:
            return False
        total += entry
        entry *= prime
    return True


@lru_cache(4096)
def profile(factors):
    """Certify [L,T-L] for the proper divisors and return L and the ordering gap."""
    if len(factors) >= 8:
        p = factors[-1]
        exponent = factors.count(p)
        core = factors[:-exponent]
        prior = profile(core)
        if prior is not None and restore_prime_power(core, p, exponent, *prior):
            return prior
    total, bits, gap = 0, 1, 0
    margin = None
    for d in divisors(factors)[:-1]:
        gap = max(gap, d - total)
        if margin is None:
            if total + d > 50000:
                return None
            bits |= bits << d
            total += d
            if total >= 1000:
                # Symmetry of subset sums gives the upper half of the interval.
                missing = ((1 << (total // 2 + 1)) - 1) & ~bits
                low = max(1, missing.bit_length())
                if 2 * low + d < total:
                    margin = low
        else:
            if d > total - 2 * margin + 1:
                return None
            total += d
    return None if margin is None else (margin, gap)


@lru_cache(4096)
def small_holes(seed, margin):
    bits = 1
    for d in divisors(seed):
        if d >= margin:
            break
        bits |= bits << d
    return tuple(e for e in range(1, margin) if not (bits >> e) & 1)


def covers_new_tail(factors, m, s, remaining):
    total = s - m
    common = gcd(s, 2 * m)
    if len(factors) < 4 or 2 * remaining * m * 4 > common * total:
        return False
    result = profile(factors)
    if result is None:
        return False
    margin, gap = result
    return (2 * remaining * m * gap <= common * (total - 2 * margin + 1)
            and (total - margin) * (factors[-1] + 1) >= s
            and all(e % common for e in small_holes(factors[:7], margin)))


def integer_pairs(sigma, deficit, low, high, excess):
    """Solve Dpq = S(p+q+1)-E on the given interval for integers p < q."""
    common = gcd(sigma, deficit)
    assert excess % common == 0
    s, d, e = sigma // common, deficit // common, excess // common
    assert d * low > s and s * (s + d) > d * e
    # Switch coordinates after a short scan near the pole of q(p).
    width = max(1, (s // d) // isqrt(d))
    split = min(high + 1, low + width)
    for p in range(low, split):
        q, remainder = divmod(s * (p + 1) - e, d * p - s)
        if remainder == 0 and p < q:
            yield p, q
    if split > high:
        return

    def sum_bound(x):
        return x + (s * (x + 1) - e) // (d * x - s)

    first_sum = 2 * split
    last_sum = max(sum_bound(split), sum_bound(high))
    residue = (e * pow(s, -1, d) - 1) % d if d > 1 else 0
    for pair_sum in range(first_sum + (residue - first_sum) % d, last_sum + 1, d):
        pair_product, remainder = divmod(s * (pair_sum + 1) - e, d)
        assert remainder == 0
        discriminant = pair_sum**2 - 4 * pair_product
        if discriminant <= 0:
            continue
        root = isqrt(discriminant)
        if root**2 == discriminant and (pair_sum - root) % 2 == 0:
            p, q = (pair_sum - root) // 2, (pair_sum + root) // 2
            if split <= p <= high and p < q:
                yield p, q


def certify_range(factors, m, s, p_bounds, q_max, n_upper, e_upper, counts):
    if covered_by_fang(n_upper, e_upper):
        return
    margin, gap = profile(factors)
    total = s - m
    if p_bounds is None:
        smallest_q = factors[-1] + 1
    else:
        low, high = p_bounds
        assert high * gap <= total - 2 * margin + 1
        total *= low + 1
        smallest_q = low + 1
    assert q_max * gap <= total - 2 * margin + 1
    assert e_upper <= total * (smallest_q + 1) - margin
    counts["terminal_intervals"] += 1
    if n_upper < 10**28:
        assert margin <= 10**14
        return

    common = gcd(s, 2 * m)
    deficit = 2 * m - s
    for e in small_holes(factors[:7], margin):
        if e % common:
            continue
        if p_bounds is None:
            q, remainder = divmod(s - e, deficit)
            assert remainder or not smallest_q <= q <= q_max
        else:
            for p, q in integer_pairs(s, deficit, low, high, e):
                # Fang covers any small-excess solution below 10^28.
                assert q > q_max or m * p * q < 10**28, (factors, p, q, e)
        counts["individual_excess_checks"] += 1


def distinct_or_square(factors, m, s, counts):
    last = factors[-1]
    deficit = 2 * m - s
    p = s // deficit + 1
    excess = s * (p + 1) - deficit * p * p
    if p > last and excess > 0 and not covered_by_fang(m * p * p, excess):
        # Check the only integer possible for a repeated new final prime,
        # including the harmless possibility that this integer is composite.
        margin, gap = profile(factors)
        total = s - m
        assert p * gap <= total - 2 * margin + 1
        assert excess <= (p + 1) * total - margin
        assert excess >= margin or excess not in small_holes(factors[:7], margin)
        counts["terminal_squares"] += 1

    lower_excluded = max(last, s // deficit)
    low = lower_excluded + 1 + lower_excluded % 2
    high = (s + isqrt(s * (s + deficit) - 1)) // deficit
    if low <= high:
        def upper(x):
            return m * s * x * (x + 1) // (deficit * x - s)

        q_max = (s * (low + 1) - 1) // (deficit * low - s)
        certify_range(factors, m, s, (low, high), q_max,
                      max(upper(low), upper(high)), s * (high + 1), counts)


def visit(factors, m, s, remaining, counts, first_prime=5, excluded_prime=None):
    assert s < 2 * m
    if factors:
        last = factors[-1]
        if s * (last + 1)**remaining <= 2 * m * last**remaining:
            return
        # This branch is separate because the prefix criterion requires
        # every prime in the remaining cofactor to be new to the prefix.
        v, w = m * last, adjoin(factors, s, last)
        if remaining > 1 and w < 2 * v:
            visit(factors + (last,), v, w, remaining - 1, counts, first_prime, excluded_prime)
        elif remaining == 1 and w > 2 * v and not covered_by_fang(v, w - 2 * v):
            full = factors + (last,)
            margin, _ = profile(full)
            excess = w - 2 * v
            assert excess <= w - v - margin
            assert excess >= margin or excess not in small_holes(full[:7], margin)

        if covers_new_tail(factors, m, s, remaining):
            counts["prefix_certificates"] += 1
            return
        if remaining == 1:
            deficit = 2 * m - s
            q_max = (s - 1) // deficit
            if q_max > last:
                certify_range(factors, m, s, None, q_max, m * q_max,
                              s - deficit * (last + 1), counts)
            return
        if remaining == 2:
            distinct_or_square(factors, m, s, counts)
            return
        p = next_prime(last)
    else:
        p = first_prime
    while s * (p + 1)**remaining > 2 * m * p**remaining:
        if p != excluded_prime:
            v, w = m * p, s * (p + 1)
            if w < 2 * v:
                visit(factors + (p,), v, w, remaining - 1, counts, first_prime, excluded_prime)
        p = next_prime(p)


def verify_through(maximum):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 6**2 < 2 * 5**2
    for k in range(3, maximum + 1):
        counts = Counter()
        visit((), 1, 1, k, counts)
        print(k, dict(counts), flush=True)


if __name__ == "__main__":
    verify_through(14)
