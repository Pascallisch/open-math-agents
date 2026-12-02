"""Check the necessary conditions in fifteen-with-25.md with Python 3.9+."""
from collections import Counter
from itertools import groupby
from math import gcd, isqrt, prod

from check_factor_bound import (
    adjoin, covers_new_tail, next_prime, profile, small_holes, visit,
)


CORE = (5, 5, 7, 11, 13, 13, 17, 19, 23)
RETAINED = tuple(CORE + (p,) for p in (47, 53, 71))


def divisor_sum(factors):
    prime_powers = (tuple(group) for _, group in groupby(factors))
    return prod(sum(block[0] ** j for j in range(len(block) + 1))
                for block in prime_powers)


def three_factor_cutoff(m, s, width, gap, common):
    """Every three-factor tail with first new prime at least the cutoff passes."""
    deficit = 2 * m - s
    if 6 * m * gap > deficit * width or 2 * m * gap > common * width:
        return None
    required_deficit = (4 * m * gap + width - 1) // width
    return (s + required_deficit + deficit - 1) // deficit


def check_prefix(factors, m, s, remaining, counts, retained, stop_prefixes=RETAINED):
    assert s < 2 * m
    if factors in stop_prefixes:
        retained.append(factors)
        return
    if remaining <= 2:
        visit(factors, m, s, remaining, counts)
        return
    last = factors[-1]
    if s * (last + 1) ** remaining <= 2 * m * last ** remaining:
        return

    # The new-prime bounds only apply after this repeated-prime branch.
    next_sigma = adjoin(factors, s, last)
    if next_sigma < 2 * m * last:
        check_prefix(factors + (last,), m * last, next_sigma, remaining - 1,
                     counts, retained, stop_prefixes)
    if covers_new_tail(factors, m, s, remaining):
        counts['prefix_certificates'] += 1
        return

    stop = None
    if remaining == 3:
        info = profile(factors)
        if info is not None:
            margin, gap = info
            common = gcd(2 * m, s)
            total = s - m
            if ((total - margin) * (last + 1) >= s and
                    all(e % common for e in small_holes(factors[:7], margin))):
                stop = three_factor_cutoff(m, s, total - 2 * margin + 1, gap, common)
                if stop is not None:
                    counts['three_factor_bounds'] += 1

    # A proper prefix mp with p new must be deficient, so (2m-s)p > s.
    lower_excluded = max(last, s // (2 * m - s))
    if stop is not None and lower_excluded + 1 >= stop:
        return
    p = next_prime(lower_excluded)
    while ((stop is None or p < stop) and
           s * (p + 1) ** remaining > 2 * m * p ** remaining):
        check_prefix(factors + (p,), m * p, s * (p + 1), remaining - 1,
                     counts, retained, stop_prefixes)
        p = next_prime(p)


def certify_other_excesses(last_prime):
    """Prove all primitive abundant completions with E different from 10 semiperfect."""
    core, core_sigma = prod(CORE), divisor_sum(CORE)
    core_total = core_sigma - core
    margin, gap = profile(CORE)
    common = gcd(core_sigma, 2 * core)
    assert (core, core_sigma, margin, gap, common) == (2416839425, 4705413120, 28, 4, 10)
    assert CORE[-1] < last_prime
    assert (core_total - margin) * (CORE[-1] + 1) >= core_sigma
    assert [e for e in small_holes(CORE, margin) if e % common == 0] == [10]
    assert last_prime * gap <= core_total - 2 * margin + 1
    counts = Counter()

    def search(factors, m, s, remaining):
        last = factors[-1]
        assert s < 2 * m and s % core_sigma == 0
        if s * (last + 1) ** remaining <= 2 * m * last ** remaining:
            return
        width = core_total * (s // core_sigma) - 2 * margin + 1
        deficit = 2 * m - s
        if remaining > 1:
            next_sigma = adjoin(factors, s, last)
            if next_sigma < 2 * m * last:
                search(factors + (last,), m * last, next_sigma, remaining - 1)

        # The current last prime passed its first layer. Its further powers
        # always pass. Only a new prime can cause a new layer condition.
        if 2 * remaining * m * gap <= common * width:
            counts['uniform'] += 1
            return
        if (2 * remaining * m * gap <= deficit * width and
                2 * (remaining - 1) * m * gap <= common * width):
            counts['first_deficit'] += 1
            return
        if remaining == 1:
            assert ((s - 1) // deficit) * gap <= width
            counts['last_prime'] += 1
            return
        lower_excluded = max(last, s // deficit)
        if remaining == 2:
            high = (s + isqrt(s * (s + deficit) - 1)) // deficit
            if lower_excluded < high:
                assert high * gap <= width and 2 * m * gap <= common * width
                counts['terminal'] += 1
            return

        stop = None
        if remaining == 3:
            stop = three_factor_cutoff(m, s, width, gap, common)
            if stop is not None:
                counts['three_factor_bounds'] += 1
        if stop is not None and lower_excluded + 1 >= stop:
            return
        p = next_prime(lower_excluded)
        while ((stop is None or p < stop) and
               s * (p + 1) ** remaining > 2 * m * p ** remaining):
            assert p * gap <= width
            search(factors + (p,), m * p, s * (p + 1), remaining - 1)
            p = next_prime(p)

    search(CORE + (last_prime,), core * last_prime, core_sigma * (last_prime + 1), 5)
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    counts = Counter()
    retained = []
    check_prefix((5, 5), 25, 31, 13, counts, retained)
    assert tuple(sorted(retained)) == RETAINED
    print('Other branches', dict(counts))
    for prefix in retained:
        print('Retained prefix', prefix, dict(certify_other_excesses(prefix[-1])))
