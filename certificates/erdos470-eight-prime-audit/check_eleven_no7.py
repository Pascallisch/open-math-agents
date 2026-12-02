"""Enumerate Ω=11 odd candidates missing 7, retaining explicit prime-power prefixes.

Run with Python 3.9+ and assertions enabled. Read eleven-no7.md for scope.
"""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / 'erdos470-coprime-to-six'))
from check_nine_blocks import fang, nextprime, profile
from check_factor_bound import integer_pairs
from check_minimum_seven import largest_abundancy
from check_ten_repeated import primes_between

# Each pair is a prime and its complete exponent. The order fixes the five
# smallest distinct primes and excludes all intervening primes.
NEXT_BLOCKS = {
    ((3, 1), (5, 1), (13, 1), (17, 1)): ((19, 2), (23, 1), (23, 2), (31, 1), (37, 1)),
    ((3, 1), (5, 1), (13, 1), (19, 1)): ((23, 1), (23, 2), (31, 1), (41, 1)),
    ((3, 1), (5, 2), (13, 1), (17, 1)): ((19, 2), (23, 1), (37, 1), (41, 1), (43, 1)),
    ((3, 2), (5, 2), (11, 2), (67, 1)): tuple((p, 1) for p in (1087, 1093, 1117, 1123, 1153, 1171, 1213, 1231)),
}
RETAINED = {prefix + (block,) for prefix, next_blocks in NEXT_BLOCKS.items() for block in next_blocks}


def eligible_excess(value):
    return value > 0 and value % 2 == 0


def profile_limits(blocks, m, sigma, remaining, first, accept_excess=eligible_excess, divisor_profile=profile):
    result = divisor_profile(blocks)
    if result is None:
        return None
    margin, gap, hits = result
    common = gcd(2 * m, sigma)
    if any(accept_excess(e) and not (hits >> e) & 1 for e in range(common, margin, common)):
        k = first**(remaining - 1)
        j = (first + 1)**(remaining - 1)
        h = 2 * m * k - sigma * j
        if h <= 0 or margin > 10**14 or m * sigma * j * k >= 10**28 * h:
            return None
    width = sigma - m - 2 * margin + 1
    cap = min(width, (m + width) // gap)
    if (gap + 1) * width < gap * m:
        cap = 0
    return margin, gap, width, cap


def exceptions(m, sigma, cap, remaining, lower, high, stats):
    """First primes at which a small deficit can prevent interleaving."""
    deficit = 2 * m - sigma
    common = gcd(2 * m, sigma)
    needed = (2 * (remaining - 1) * m + cap - 1) // cap
    candidates = set(primes_between(lower, min(high, (sigma + needed - 1) // deficit)))
    if common * cap >= 2 * (remaining - 2) * m:
        stats["two-block windows"] += 1
        return candidates

    stats["three-block windows"] += 1
    needed = (2 * (remaining - 2) * m + cap - 1) // cap
    for small_deficit in range(common, needed, common):
        # The second factor repeats the first.
        discriminant = sigma**2 + 4 * deficit * (sigma + small_deficit)
        root = isqrt(discriminant)
        if root**2 == discriminant:
            p, remainder = divmod(sigma + root, 2 * deficit)
            if not remainder and lower < p <= high:
                candidates.add(p)
        # The second factor is distinct. Composite integer solutions only enlarge the search.
        upper = (sigma + isqrt(sigma * (sigma + deficit) + deficit * small_deficit)) // deficit
        upper = min(high, upper)
        if upper > lower:
            for p, _ in integer_pairs(sigma, deficit, lower + 1, upper, -small_deficit):
                candidates.add(p)
            stats["two-prime deficit equations"] += 1
    return {p for p in candidates if nextprime(p - 1) == p}


def terminal(blocks, m, sigma, low, high, q_max, n_max, e_max, stats, accept_excess=eligible_excess,
             divisor_profile=profile):
    if fang(n_max, e_max):
        return
    margin, gap, hits = divisor_profile(blocks)
    width = sigma - m
    q_min = blocks[-1][0] + 1
    if low is not None:
        assert gap * high <= width - 2 * margin + 1
        width *= low + 1
        q_min = low + 1
    assert gap * q_max <= width - 2 * margin + 1
    assert e_max <= (q_min + 1) * width - margin
    stats["terminal intervals"] += 1
    if n_max < 10**28:
        assert margin <= 10**14
        return
    common = gcd(sigma, 2 * m)
    deficit = 2 * m - sigma
    for excess in range(common, margin, common):
        if not accept_excess(excess) or (hits >> excess) & 1:
            continue
        stats["terminal excess equations"] += 1
        if low is None:
            q, rem = divmod(sigma - excess, deficit)
            assert rem or q < q_min or q > q_max or fang(m * q, excess)
        else:
            for p, q in integer_pairs(sigma, deficit, low, high, excess):
                assert q > q_max or fang(m * p * q, excess)


def visit(blocks, m, sigma, remaining, stats, reached, retained=RETAINED, accept_excess=eligible_excess):
    if blocks in retained:
        reached.add(blocks)
        return
    deficit = 2 * m - sigma
    assert deficit > 0

    def possible(x):
        return sigma * (x + 1)**remaining > 2 * m * x**remaining

    common = gcd(2 * m, sigma)
    last = blocks[-1][0]
    lower = max(7, last)
    first = nextprime(lower)
    numerator, denominator = largest_abundancy(first, remaining)
    if sigma * numerator <= 2 * m * denominator:
        return
    cap = 0
    result = profile_limits(blocks, m, sigma, remaining, first, accept_excess)
    if result is not None:
        margin, gap, width, cap = result
        if (2 * remaining * m * gap <= common * width
                and (sigma - m - margin) * (last + 1) >= sigma):
            stats["packed prefixes"] += 1
            return
        if cap * common >= 2 * (remaining - 1) * m:
            lower = max(lower, cap)
            stats["interleaved prefixes"] += 1

    if not possible(lower + 1):
        return
    if remaining == 1:
        q_max = (sigma - 1) // deficit
        if q_max > lower:
            terminal(blocks, m, sigma, None, None, q_max, m * q_max,
                     sigma - deficit * (lower + 1), stats, accept_excess)
        return

    if remaining == 2:
        p = sigma // deficit + 1
        excess = sigma * (p + 1) - deficit * p*p
        if p > lower and accept_excess(excess) and not fang(m * p*p, excess):
            margin, gap, hits = profile(blocks)
            assert gap * p <= sigma - m - 2 * margin + 1
            assert excess <= (p + 1) * (sigma - m) - margin
            assert excess >= margin or (hits >> excess) & 1
            stats["terminal squares"] += 1
        low = max(lower, sigma // deficit) + 1
        high = (sigma + isqrt(sigma * (sigma + deficit) - 1)) // deficit
        if low > high:
            return
        if high - low < 3000:
            low = nextprime(low - 1)
        if low > high:
            return
        q_max = (sigma * (low + 1) - 1) // (deficit * low - sigma)
        if high - low < 50 and nextprime(low) > q_max:
            return
        n_max = max(m * sigma * x * (x + 1) // (deficit * x - sigma) for x in (low, high))
        terminal(blocks, m, sigma, low, high, q_max, n_max, sigma * (high + 1), stats, accept_excess)
        return

    lower = max(lower, sigma // deficit)
    if not possible(lower + 1):
        return
    # Find the last possible integer under the abundance envelope.
    lo, hi = lower + 1, (2 * remaining * m - 1) // deficit
    while lo <= hi:
        mid = (lo + hi) // 2
        if possible(mid):
            lo = mid + 1
        else:
            hi = mid - 1
    upper = hi
    if cap > lower and cap * common >= 2 * (remaining - 3) * m:
        keep = exceptions(m, sigma, cap, remaining, lower, min(cap, upper), stats)
        primes = sorted(keep.union(primes_between(cap, upper)))
    else:
        primes = primes_between(lower, upper)

    for prime in primes:
        power = scale = 1
        for exponent in range(1, remaining + 1):
            power *= prime
            scale += power
            enlarged = m * power
            total = sigma * scale
            if total >= 2 * enlarged:
                if exponent == remaining and total > 2 * enlarged:
                    excess = total - 2 * enlarged
                    if accept_excess(excess) and not fang(enlarged, excess):
                        margin, _, hits = profile(blocks + ((prime, exponent),))
                        assert excess <= total - enlarged - margin
                        assert excess >= margin or (hits >> excess) & 1
                break
            if exponent < remaining:
                visit(blocks + ((prime, exponent),), enlarged, total, remaining - exponent,
                      stats, reached, retained, accept_excess)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    reached = set()
    stats = Counter()
    # If 3 also does not occur, the published coprime-to-42 bound gives Ω>=21.
    for a in range(1, 12):
        for b in range(12 - a):
            m = 3**a * 5**b
            sigma = ((3**(a + 1) - 1) // 2) * ((5**(b + 1) - 1) // 4)
            assert sigma < 2 * m
            remaining = 11 - a - b
            if remaining:
                blocks = tuple((p, e) for p, e in ((3, a), (5, b)) if e)
                visit(blocks, m, sigma, remaining, stats, reached)
    assert reached == RETAINED, sorted(RETAINED - reached)
    print('Retained', len(reached), 'complete prime-power prefixes')
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    verify()
