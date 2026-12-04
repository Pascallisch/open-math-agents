"""Independent range proof using only the static list of divisor-sum witnesses."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import gzip
from math import isqrt, prod
from pathlib import Path
import sys


def verify(bound, filename, witnesses_only=False):
    primes = tuple(n for n in range(3, bound + 1, 2)
                   if all(n % d for d in range(2, isqrt(n) + 1)))
    raw = Path(filename).read_bytes()
    if str(filename).endswith('.gz'):
        raw = gzip.decompress(raw)
    profiles = []
    seen = set()
    for row in raw.splitlines():
        n, *coins = map(int, row.split())
        assert n not in seen
        seen.add(n)
        powers = []
        w = n
        coordinate_sums = []
        for p in primes:
            a = 0
            while w % p == 0:
                a += 1
                w //= p
            powers.append(a)
            coordinate_sums.append((p ** (a + 1) - 1) // (p - 1))
        assert w == 1
        total = prod(coordinate_sums)
        assert total > 2 * n and sum(coins) == total - 2 * n
        assert len(set(coins)) == len(coins) and all(0 < d < n and n % d == 0 for d in coins)
        assert all(total * (s - 1) < 2 * n * s
                   for a, s in zip(powers, coordinate_sums) if a)
        profiles.append(tuple(powers))

    if witnesses_only:
        print('distinct primitive abundant integers and verified omission witnesses', len(profiles))
        print('witness table uncompressed SHA256', sha256(raw).hexdigest())
        return

    stats = Counter()
    def cover(i, limiting_index, possible):
        stats['nodes'] += 1
        if limiting_index <= 2:
            stats['nonabundant boxes'] += 1
            return
        if any(not any(a[i:]) for a in possible):
            stats['covered boxes'] += 1
            return
        assert i < len(primes) and possible
        p = primes[i]
        thresholds = sorted({0} | {a[i] for a in possible})
        for j, lower in enumerate(thresholds):
            upper_index = limiting_index
            if j + 1 < len(thresholds):
                stop = p ** thresholds[j + 1]
                upper_index *= Fraction(stop - 1, stop)
            eligible = [a for a in possible if a[i] <= lower]
            cover(i + 1, upper_index, eligible)

    cover(0, prod(Fraction(p, p - 1) for p in primes), profiles)
    print('odd input primes', primes)
    print('distinct primitive abundant integers and explicit witnesses', len(profiles))
    print('witness table SHA256', sha256(raw).hexdigest())
    print('independent coordinate-threshold boxes', dict(stats))


if __name__ == '__main__':
    verify(int(sys.argv[1]), sys.argv[2], '--only-witnesses' in sys.argv[3:])
