"""Exclude odd weird multiples of 27 with exactly eleven prime factors."""

from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nine import visit
from check_nine_blocks import search


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # With no further primes, 3^11 is deficient.
    assert (3**12 - 1) // 2 < 2 * 3**11
    block_counts = Counter()
    for exponent in range(3, 11):
        power = 3**exponent
        sigma = (3 * power - 1) // 2
        search(((3, exponent),), power, sigma, 11 - exponent, block_counts,
               two_level=True)
    print("Complete prime-power blocks", dict(sorted(block_counts.items())))

    # The single-factor traversal also permits a fourth or later copy of 3.
    single_counts = Counter()
    visit((3, 3, 3), 27, 40, 8, single_counts, two_level=True)
    print("Individual prime factors", dict(sorted(single_counts.items())))


if __name__ == "__main__":
    verify()
