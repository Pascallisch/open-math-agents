"""Rebuild Posca's initial pair set and sum the authenticated per-unit receipts.

Pass the path to Posca's immutable units_9.txt. The deeper numerical loop is
independent work still to be replayed.
"""
from ast import literal_eval
from collections import Counter
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import re
import sys


def new_primes(numerator, denominator, previous, remaining):
    assert numerator < denominator
    p = previous + 2
    while numerator*(p+1)**remaining > denominator*p**remaining:
        if p % 3 == 1 and gcd(p+1, 3*5*7*157*317) == 1:
            if all(p % i for i in range(3, isqrt(p)+1, 2)):
                yield p
        p += 2


def main(path):
    source = path.read_bytes()
    assert sha256(source).hexdigest() == 'a6c041d079a556d9c373ea530c14db3b4a055fdccac2d434facef2ce56c426bf'
    observed = set()
    counts = Counter()
    for line in source.decode().splitlines():
        row = re.fullmatch(r"UNIT_DONE (\d+),(\d+) secs=[\d.]+ stats=(\{[^}]+\}) hits=(\d+)", line)
        assert row
        pair = (int(row[1]), int(row[2]))
        assert pair not in observed
        observed.add(pair)
        stats = literal_eval(row[3])
        assert all(isinstance(n, int) and n >= 0 for n in stats.values())
        assert stats['prefixes'] == stats['W'] + stats['F'] + stats['empty']
        counts.update(stats)
        counts['hits'] += int(row[4])
    a = 104*sum(317**i for i in range(5))
    b = 105*317**4
    expected = {(p, q) for p in new_primes(a, b, 941, 9)
                for q in new_primes(a*(p+1), b*p, p, 8)}
    assert observed == expected and len(expected) == 223
    assert counts['prefixes'] == 11_663_515
    print('Exact starting-pair sets match:', len(expected))
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
