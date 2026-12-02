"""Replay the 11-free squarefree branch by directly testing small second deficits."""
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nine import next_prime, profile, small_holes


def primes(low, high):
    if low > high:
        return
    q = next_prime(low-1)
    while q <= high:
        yield q
        q = next_prime(q)


def can_be_abundant(m, s, low, slots):
    if s*(low+1)**slots <= 2*m*low**slots:
        return False
    p = low-1
    for _ in range(slots):
        p = next_prime(p)
        s *= p+1
        m *= p
    return s > 2*m


def visit(factors, slots, counts):
    m = prod(factors)
    s = prod(p+1 for p in factors)
    d = 2*m-s
    assert d > 0 and d % 12 == 6
    low = factors[-1]+1
    if not can_be_abundant(m, s, low, slots):
        return
    if slots >= 2:
        low = max(low, s//d+1)
    high = (2*slots*m-1)//d
    if not can_be_abundant(m, s, low, slots):
        return

    common = gcd(s, 2*m)
    cap = 0
    info = profile(factors)
    if info is not None:
        margin, gap = info
        width = s-m-2*margin+1
        holes = small_holes(factors, margin)
        if (gap+1)*width >= gap*m and not any(e % common == 0 and e % 12 == 6 for e in holes):
            cap = min(width, (m+width)//gap)

    # Only the primes possibly escaping the interleaving argument are visited.
    upper = min(cap, high)
    inside = set()
    if low <= upper:
        if cap*common >= 2*(slots-1)*m:
            counts['first-prime windows'] += 1
        elif slots >= 3 and cap*common >= 2*(slots-3)*m:
            k1 = (2*(slots-1)*m-1)//cap+1
            inside.update(primes(low, min(upper, (s+k1-1)//d)))
            if cap*common < 2*(slots-2)*m:
                counts['three-block windows'] += 1
                k2 = (2*(slots-2)*m-1)//cap+1
                deficits = [v for v in range(common, k2, common) if v % 12 == 6]
                if deficits:
                    limit = min(upper, (s+isqrt(s*(s+d)+d*max(deficits)))//d)
                    for p in primes(low, limit):
                        for v in deficits:
                            q, rem = divmod(s*(p+1)+v, d*p-s)
                            counts['individual deficit tests'] += 1
                            if not rem and q > p:
                                inside.add(p)
                                break
            else:
                counts['two-block windows'] += 1
        else:
            inside.update(primes(low, upper))
    for p in sorted(inside):
        if not can_be_abundant(m, s, p, slots):
            break
        assert slots >= 2 and s*(p+1) < 2*m*p
        visit(factors+(p,), slots-1, counts)
    outside = max(low, cap+1)
    if can_be_abundant(m, s, outside, slots):
        for p in primes(outside, high):
            if not can_be_abundant(m, s, p, slots):
                break
            assert slots >= 2 and s*(p+1) < 2*m*p
            visit(factors+(p,), slots-1, counts)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    counts = Counter()
    p = 13
    first = []
    while can_be_abundant(105, 192, p, 8):
        first.append(p)
        visit((3,5,7,p), 7, counts)
        p = next_prime(p)
    assert len(first) == 15 and first[-1] == 71 and p == 73
    assert counts == {'first-prime windows':993,'three-block windows':1187,
                      'individual deficit tests':150640}
    print('First primes', first)
    print('Audit', dict(sorted(counts.items())))


if __name__ == '__main__':
    verify()
