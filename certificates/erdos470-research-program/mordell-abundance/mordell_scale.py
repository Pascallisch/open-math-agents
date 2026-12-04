"""Direct inverse test for both signs of the published Bennett--Ghadermarzi tables.

Run python mordell_scale.py positive PREFIX FIRST LAST. Expects the original
PDFs as PREFIX-p1.pdf etc., or PREFIX-n1.pdf etc. in negative mode.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import re
import subprocess

from sympy import factorint, isprime


@lru_cache(maxsize=65536)
def factors(n):
    fac = tuple((int(p), int(e)) for p, e in factorint(n).items())
    assert prod(p**e for p, e in fac) == n
    assert all(p < 2**64 and isprime(p) for p, _ in fac)
    return fac


@lru_cache(maxsize=65536)
def divisors(n):
    result = [1]
    for p, e in factors(n):
        result = [a * p**i for a in result for i in range(e + 1)]
    return result


def sigma_value(base_factors, power, removed):
    result = 1
    for p, exponent in base_factors:
        multiplicity = power * exponent
        while removed % p == 0:
            removed //= p
            multiplicity -= 1
        assert multiplicity >= 0
        result *= (p**(multiplicity + 1) - 1) // (p - 1)
    assert removed == 1
    return result


def preimages(base, power, magnitude):
    two_part = (base & -base)**power
    twice_k = 2 * magnitude
    if twice_k % two_part:
        return
    odd_base = base // (base & -base)
    odd_power = odd_base**power
    fac = factors(odd_base)
    for odd_scale in divisors(gcd(odd_power, twice_k // two_part)):
        scale = two_part * odd_scale
        n = odd_power // odd_scale
        yield n, scale, sigma_value(fac, power, odd_scale) - 2*n


def records(data):
    """Read successive physical rows including continuation lines and page breaks."""
    points = []
    k = count = None
    pair = re.compile(r'\[\s*(-?\d+)\s*,\s*(-?\d+)\s*\]')
    for raw in data.splitlines():
        line = raw.strip()
        if not line:
            continue
        bracket = line.index('[')
        header = line[:bracket].split()
        if header:
            if k is not None:
                assert len(points) == count
                yield k, points
            k, count = map(int, header)
            points = []
        assert k is not None
        offset = bracket
        for point in pair.finditer(line, bracket):
            assert not line[offset:point.start()].strip()
            points.append(tuple(map(int, point.groups())))
            offset = point.end()
        assert not line[offset:].strip()
    assert k is not None and len(points) == count
    yield k, points


def census(sign, prefix, first, last):
    for i in range(first, last + 1):
        path = Path(f"{prefix}-{'p' if sign == 'positive' else 'n'}{i}.pdf")
        text = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode()
        rows = signed = tested = abundant = 0
        hits = []
        seen_k = set()
        for raw_k, points in records(text):
            mag = abs(raw_k)
            assert (i - 1)*10**6 < mag <= i*10**6 and mag not in seen_k
            seen_k.add(mag)
            k = mag if sign == 'positive' else -mag
            assert all(y*y == x*x*x+k for x,y in points)
            unique = set(points)
            assert len(unique) == len(points) and all((x,-y) in unique for x,y in points)
            rows += 1
            signed += len(points)
            for x, y in points:
                if min(x, y) <= 0:
                    continue
                base, power = (x, 3) if k > 0 else (y, 2)
                for n, scale, e in preimages(base, power, mag):
                    tested += 1
                    abundant += e > 0
                    if e * scale == 2*mag:
                        hits.append((n, e, scale, x, y, k))
        print(i, sha256(path.read_bytes()).hexdigest(), rows, signed, tested, abundant, hits, flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('sign', choices=['positive', 'negative'])
    cli.add_argument('prefix')
    cli.add_argument('first', type=int)
    cli.add_argument('last', type=int)
    args = cli.parse_args()
    census(args.sign, args.prefix, args.first, args.last)
