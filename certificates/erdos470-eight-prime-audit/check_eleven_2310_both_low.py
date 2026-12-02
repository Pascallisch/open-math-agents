"""Exclude all five high primes at excess 2310 when 1153 and 1163 are present."""

import argparse
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_2310_high_primes import exclude, prime_list


# The preceding first-prime certificate reduces q to the primes in [2311,3391].
# Each row records the endpoints and the counts of first, second and terminal prefixes.
BANDS = (
    (2311, 2440, 18, 8998, 43041),
    (2441, 2620, 19, 8404, 21612),
    (2621, 2800, 27, 10306, 15264),
    (2801, 2999, 23, 7483, 7207),
    (3000, 3391, 48, 12018, 4836),
)


def verify(band=None):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    primes = prime_list(240000)
    z, s = 1153*1163, 1154*1164
    assert BANDS[0][0] == 2311 and BANDS[-1][1] == 3391
    assert all(a[1]+1 == b[0] for a, b in zip(BANDS, BANDS[1:]))
    total = Counter()
    for i, (low, high, first, second, terminal) in enumerate(BANDS, start=1):
        if band is not None and i != band:
            continue
        seen = Counter()
        for q in primes:
            if low <= q <= high:
                exclude(z*q, s*(q+1), 4, q, seen, primes)
        assert (seen[4], seen[3], seen[2]) == (first, second, terminal)
        total.update(seen)
        print('First prime', low, 'through', high, 'prefixes with 4, 3 and 2 primes left',
              seen[4], seen[3], seen[2], flush=True)
    if band is None:
        assert (total[4], total[3], total[2]) == (135, 47209, 91960)
        print('Excluded first-prime trees', total[4], 'ordered pairs', total[3],
              'terminal pair checks', total[2])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--band', type=int, choices=range(1, len(BANDS)+1))
    verify(parser.parse_args().band)
