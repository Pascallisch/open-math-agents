"""Exclude multiples of 49 with eleven prime factors counted with multiplicity."""

from collections import Counter
from functools import partial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_eight_distinct import eleven_factor_profile
from check_eleven_no7 import terminal, visit
from check_ten_compositions import compositions, visit as visit_composition


def eligible(excess):
    return excess > 0 and excess % 4 == 2


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    full_seeds = proper_seeds = patterns = 0
    intervals = Counter()
    endpoints = Counter()
    for a in range(1, 9):
        for b in range(2, 11 - a):
            blocks = ((3, 1), (5, a), (7, b))
            m = 3 * 5**a * 7**b
            sigma = 4 * ((5**(a + 1) - 1) // 4) * ((7**(b + 1) - 1) // 6)
            remaining = 10 - a - b
            if remaining == 0:
                assert m < 10**21
                full_seeds += 1
                continue

            assert sigma < 2 * m
            proper_seeds += 1
            reached = set()
            visit(blocks, m, sigma, remaining, intervals, reached, retained=set(), accept_excess=eligible)
            assert not reached
            for exponents in compositions(remaining):
                visit_composition(blocks, m, sigma, exponents, endpoints,
                                  profile_for=eleven_factor_profile, eligible=eligible,
                                  terminal=partial(terminal, accept_excess=eligible))
                patterns += 1
    assert (full_seeds, proper_seeds, patterns) == (8, 28, 247)
    print("Verified", full_seeds, "full seeds,", proper_seeds, "proper seeds and", patterns, "tail patterns")
    print("Prime-power traversal", dict(sorted(intervals.items())))
    print("Prescribed exponent traversal", dict(sorted(endpoints.items())))


if __name__ == "__main__":
    verify()
