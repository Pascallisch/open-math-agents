"""Exclude squarefree odd weird n with Ω(n)=11, 105 dividing n and 11 absent."""
from collections import Counter
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_no7 import exceptions
from check_nine_blocks import nextprime, profile
from check_ten_repeated import primes_between


@lru_cache(8192)
def largest_multiplier(first, remaining):
    """Use the smallest remaining distinct primes for maximal abundancy."""
    primes = [first]
    while len(primes) < remaining:
        primes.append(nextprime(primes[-1]))
    return prod(p+1 for p in primes), prod(primes)


def visit(blocks, m, sigma, remaining, counts):
    deficit = 2*m - sigma
    assert deficit > 0
    last = blocks[-1][0]
    numerator, denominator = largest_multiplier(nextprime(last), remaining)
    if sigma*numerator <= 2*m*denominator:
        return
    common = gcd(sigma, 2*m)
    cap = 0
    result = profile(blocks)
    if result is not None:
        margin, gap, hits = result
        covered = all((hits >> e) & 1 for e in range(common, margin, common) if e % 12 == 6)
        if covered:
            width = sigma - m - 2*margin + 1
            if (2*remaining*m*gap <= common*width
                    and (sigma-m-margin)*(last+1) >= sigma):
                counts['packed prefixes'] += 1
                return
            if (gap+1)*width >= gap*m:
                cap = min(width, (m+width)//gap)

    lower = last
    if cap > 0 and common*cap >= 2*(remaining-1)*m:
        lower = max(lower, cap)
        counts['interleaved prefixes'] += 1
    # Every surviving node in this specific traversal has >=3 positions.
    # Lower cutoffs from proper-prefix deficiency may only be used then.
    assert remaining >= 3
    lower = max(lower, sigma//deficit)
    start = nextprime(lower)
    numerator, denominator = largest_multiplier(start, remaining)
    if sigma*numerator <= 2*m*denominator:
        return

    low, high = start, (2*remaining*m-1)//deficit
    while low <= high:
        middle = (low+high)//2
        if sigma*(middle+1)**remaining > 2*m*middle**remaining:
            low = middle+1
        else:
            high = middle-1
    if cap > lower and cap*common >= 2*(remaining-3)*m:
        keep = exceptions(m, sigma, cap, remaining, lower, min(cap, high), counts)
        candidates = sorted(keep.union(primes_between(cap, high)))
    else:
        candidates = primes_between(lower, high)
    for p in candidates:
        numerator, denominator = largest_multiplier(p, remaining)
        if sigma*numerator <= 2*m*denominator:
            break
        visit(blocks+((p,1),), m*p, sigma*(p+1), remaining-1, counts)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    numerator, denominator = largest_multiplier(73,8)
    assert 192*numerator < 210*denominator
    primes = list(primes_between(11,71))
    assert len(primes) == 15
    counts = Counter()
    for p in primes:
        blocks = tuple((q,1) for q in (3,5,7,p))
        visit(blocks, 105*p, 192*(p+1), 7, counts)
    assert counts == {'packed prefixes':990, 'interleaved prefixes':3,
                      'three-block windows':1187, 'two-prime deficit equations':406}
    print('First primes', primes)
    print('Certificates', dict(sorted(counts.items())))


if __name__ == '__main__':
    verify()
