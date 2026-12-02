"""Derive an upper bound on X=5^a from free support and shifted-cofactor intervals."""
from collections import Counter
from math import gcd
from pathlib import Path
from runpy import run_path
import sys

shared = run_path(str(Path(__file__).with_name('shifted_crt.py')))
free_pair_cap = shared['free_pair_cap']
free_candidates = shared['free_candidates']
tail_progression = shared['tail_progression']
compatible = shared['compatible']
small_primes = shared['SMALL_PRIMES']


def run(width):
    maximum = 0
    realizing = ()
    stats = Counter()

    def descend(m, s, prefix, left):
        nonlocal maximum, realizing
        stats['free prefixes'] += 1
        d = 8*m - 5*s
        previous = prefix[-1] if prefix else 5
        if d < 0:
            stats['saturated proper prefixes'] += 1
            bound = (s - 1)//(-d)
            if bound > maximum:
                maximum, realizing = bound, prefix
            return
        assert d > 0
        if left != 2:
            for p in free_candidates(m, s, previous, left):
                descend(m*p, s*(p + 1), prefix + (p,), left - 1)
            return
        bound = free_pair_cap(m, s, previous)
        if bound is None:
            return
        stats['last-pair windows'] += 1
        power = 25
        while power <= maximum:
            power *= 5
        while power <= bound:
            A = (5*power - 1)*s
            B = 8*m*power
            D = B - A
            assert D > 0
            if gcd(5*power - 1, m) == 1:
                low = max(previous + 2, A//D + 1) | 1
                high = (2*B - 1)//D
                while low <= high:
                    if all(low == r or low % r for r in small_primes) and compatible(m, s, low):
                        break
                    low += 2
                if low <= high:
                    interval = tail_progression(m, s, power, low)
                    if interval is not None:
                        first, end, _ = interval
                        stats['projected intervals'] += 1
                        if first < end:
                            stats['nonempty progressions'] += 1
                            maximum, realizing = power, prefix
            power *= 5

    descend(1, 1, (), width)
    exponent = 1
    while 5**(exponent + 1) <= maximum:
        exponent += 1
    print('width', width, 'X upper bound', maximum, 'permitted exponent at most', exponent,
          'realizing prefix', realizing, 'counts', dict(stats), flush=True)
    return exponent


if __name__ == '__main__':
    for width in map(int, sys.argv[1:]):
        run(width)
