"""Exclude the fifteen-factor prefixes listed in fifteen-prefixes.md."""
from collections import Counter
from math import prod

from check_factor_bound import next_prime
from check_fifteen_25 import check_prefix, divisor_sum


def exclude(prefix):
    counts = Counter()
    retained = []
    check_prefix(prefix, prod(prefix), divisor_sum(prefix), 15 - len(prefix),
                 counts, retained)
    assert not retained
    return counts


def exclude_larger_primes(prefix, lower_excluded):
    """Exclude every continuation whose next prime exceeds lower_excluded."""
    assert lower_excluded >= prefix[-1]
    m, s = prod(prefix), divisor_sum(prefix)
    remaining = 15 - len(prefix)
    p = next_prime(lower_excluded)
    candidates = []
    counts = Counter()
    while s * (p + 1) ** remaining > 2 * m * p ** remaining:
        candidates.append(p)
        counts.update(exclude(prefix + (p,)))
        p = next_prime(p)
    return candidates, counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for prefix in ((5, 7, 7), (5, 7, 11, 11)):
        print(prefix, dict(exclude(prefix)), flush=True)
    for prefix, lower_excluded in (((5, 7), 11), ((5, 7, 11), 13),
                                   ((5, 7, 11, 13), 13)):
        candidates, counts = exclude_larger_primes(prefix, lower_excluded)
        print(prefix, 'next factor greater than', lower_excluded, candidates, dict(counts), flush=True)

    start = (5, 7, 11, 13, 13)
    partial = start + (17, 19, 23)
    exceptions = (partial + (29,), partial + (31,))
    counts = Counter()
    retained = []
    check_prefix(start, prod(start), divisor_sum(start), 15 - len(start),
                 counts, retained, exceptions)
    assert tuple(sorted(retained)) == exceptions
    print(start, 'retained', retained, dict(counts), flush=True)
