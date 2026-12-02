"""Exclude the 315 prefix for an odd weird number with eleven prime factors."""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / "erdos470-coprime-to-six"))
from check_nine_blocks import fang, nextprime, profile, terminal_check
from check_factor_bound import integer_pairs


def eligible_excess(value):
    return value >= 630 and value % 12 == 6


@lru_cache(8192)
def profile_limits(blocks, m, sigma):
    result = profile(blocks)
    if result is None:
        return None
    margin, gap, hits = result
    common = gcd(2 * m, sigma)
    if any(eligible_excess(e) and not (hits >> e) & 1 for e in range(common, margin, common)):
        return None
    width = sigma - m - 2 * margin + 1
    cap = min(width, (m + width) // gap)
    if (gap + 1) * width < gap * m:
        cap = 0
    return margin, gap, width, cap


def primes_between(low, high):
    """Enumerate primes strictly above low and at most high."""
    if low >= high:
        return
    p = nextprime(low)
    while p <= high:
        yield p
        p = nextprime(p)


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
        if small_deficit % 12 != 6:
            continue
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


def search(blocks, m, sigma, remaining, stats):
    stats["nodes"] += 1
    deficit = 2 * m - sigma
    assert deficit > 0

    def possible(x):
        return sigma * (x + 1)**remaining > 2 * m * x**remaining

    last = blocks[-1][0]
    if not possible(last + 1):
        return
    common = gcd(2 * m, sigma)
    lower = last
    cap = 0
    result = profile_limits(blocks, m, sigma)
    if result is not None:
        margin, gap, width, cap = result
        if (2 * remaining * m * gap <= common * width
                and (sigma - m - margin) * (last + 1) >= sigma):
            stats["packed prefixes"] += 1
            return
        if cap > 0 and cap * common >= 2 * (remaining - 1) * m:
            lower = max(lower, cap)
            stats["interleaved prefixes"] += 1

    if not possible(lower + 1):
        return
    if remaining == 1:
        q_max = (sigma - 1) // deficit
        if q_max > lower:
            terminal_check(blocks, m, sigma, None, None, q_max, m * q_max,
                           sigma - deficit * (lower + 1), stats, eligible_excess)
        return

    if remaining == 2:
        p = sigma // deficit + 1
        excess = sigma * (p + 1) - deficit * p*p
        if p > lower and eligible_excess(excess) and not fang(m * p*p, excess):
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
        terminal_check(blocks, m, sigma, low, high, q_max, n_max,
                       sigma * (high + 1), stats, eligible_excess)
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
                    if eligible_excess(excess) and not fang(enlarged, excess):
                        margin, _, hits = profile(blocks + ((prime, exponent),))
                        assert excess <= total - enlarged - margin
                        assert excess >= margin or (hits >> excess) & 1
                break
            if exponent < remaining:
                search(blocks + ((prime, exponent),), enlarged, total, remaining - exponent, stats)


def verify_seed():
    from check_nine_blocks import divisors
    base = ((3, 2), (5, 1), (7, 1))
    ds = divisors(base)
    assert ds[-1] == 315 and sum(ds) == 624
    for repeated in (3, 5, 7):
        larger = tuple((p, a + int(p == repeated)) for p, a in base)
        assert sum(divisors(larger)) > 630 * repeated
    attainable = 1
    for d in ds:
        attainable |= attainable << d
    assert all((attainable >> e) & 1 for e in range(6, 625, 12))
    assert nextprime(104) == 107
    assert nextprime(727) == 733 and 624 * 734**7 <= 630 * 733**7
    return base


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    base = verify_seed()
    stats = Counter()
    search(base, 315, 624, 7, stats)
    print(dict(sorted(stats.items())))
