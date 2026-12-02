"""Exclude the first-prime interval [2,050,000, 2,300,000) of the four-prime tail."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from check_distinct_next import M, S, verify


def check_size_bound():
    cutoff = 2050000
    augmented_deficit = 2 * M - S + 10
    assert S < augmented_deficit * cutoff < 4 * S
    numerator = 27 * M * cutoff**4 * S**3
    denominator = (augmented_deficit * cutoff - S)**3
    assert numerator // denominator == 60203709741132843265439135665351767699942


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('lower', nargs='?', type=int, default=2050000)
    parser.add_argument('upper', nargs='?', type=int, default=2300000)
    parser.add_argument('--native', type=Path, default=here / 'check_distinct_jumps')
    args = parser.parse_args()
    assert 2050000 <= args.lower < args.upper <= 2300000
    check_size_bound()
    total = Counter()
    for start in range(args.lower, args.upper, 25000):
        stop = min(args.upper, start + 25000)
        counts = verify(start, stop, args.native)
        total.update(counts)
        print(start, stop, dict(counts), flush=True)
    if (args.lower, args.upper) == (2050000, 2300000):
        expected = dict(primes=17129, gcd10=9315, narrow_pairs=545843282,
                        near_odd=271530580, pair_products=615670662,
                        far_products=240094, far_first_factors=4903)
        assert total == expected
    print('Total', dict(total))
