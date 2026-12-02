"""Enumerate the six possible ordered patterns above 1155 with one squared prime.

Run with no arguments for the full verification, or a position from 1 through 6
for one traversal. The no-argument run also verifies the shared outer interval.
"""
from collections import Counter
from functools import lru_cache, partial
from math import gcd, isqrt, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
certificates = Path(__file__).resolve().parent
sys.path.insert(0, str(certificates))
from check_eleven_nine_distinct import block_values, has_small_prime, inherited_profile
from check_eleven_no7 import terminal
from check_ten_compositions import final_pair, final_power, possible
from check_ten_repeated import integer_pairs, nextprime, primes_between

BASE = ((3, 1), (5, 1), (7, 1), (11, 1))
OUTER = BASE + ((547, 1), (1291, 1))


def eligible(e):
    return e >= 2310 and e % 36 in (6, 30)


terminal_for = partial(terminal, accept_excess=eligible, divisor_profile=inherited_profile)


@lru_cache(32768)
def limits(blocks, m, sigma, exponents):
    result = inherited_profile(blocks)
    if result is None:
        return None
    margin, gap, hits = result
    common = gcd(sigma, 2*m)
    last = blocks[-1][0]
    for excess in range(common, margin, common):
        if not eligible(excess) or (hits >> excess) & 1:
            continue
        if has_small_prime(gcd(excess // common, sigma // common), last):
            continue
        # Bound n at small unrepresented excess using the Fang cutoff.
        minima = []
        p = last
        for a in exponents:
            p = nextprime(p)
            minima.extend([p]*a)
        k = prod(minima[:-1])
        j = prod(p + 1 for p in minima[:-1])
        h = 2*m*k - sigma*j
        if h <= 0 or margin > 10**14 or m*sigma*j*k >= 10**28*h:
            return None
        break
    width = sigma - m - 2*margin + 1
    cap = min(width, (m + width)//gap) if (gap + 1)*width >= gap*m else 0
    return margin, gap, width, cap


def possible_low_deficit(m, sigma, p, a, b, threshold):
    """Does a second block q^b have any permitted small integer deficit?"""
    power = p**a
    next_sigma = sigma * sum(p**i for i in range(a+1))
    deficit = 2*m*power - next_sigma
    if deficit <= 0:
        return False
    low = max(p + 1, next_sigma // deficit + 1)
    if b == 2:
        discriminant = next_sigma**2 + 4*deficit*(next_sigma + threshold - 1)
        high = (next_sigma + isqrt(discriminant)) // (2*deficit)
    else:
        assert b == 1
        high = (next_sigma + threshold - 1) // deficit
    if low > high:
        return False
    if high - low > 4:
        return True
    for q in range(low, high+1):
        delta = deficit*q**b - next_sigma*sum(q**i for i in range(b))
        if q % 2 and 0 < delta < threshold and delta % 36 in (6, 30):
            return True
    return False


def exceptional_first_primes(m, sigma, exponents, cap, low, high, stats):
    """Return a superset of first primes needing explicit recursion, or None to search all."""
    deficit = 2*m - sigma
    common = gcd(sigma, 2*m)
    h = len(exponents)
    needed = (2*(h-1)*m + cap - 1)//cap
    if exponents[0] > 1:
        needed = max(needed, deficit)
    cut = min(high, (sigma + needed - 1)//deficit)
    keep = set(primes_between(low-1, cut))
    if common*cap >= 2*(h-2)*m:
        return keep

    k = (2*(h-2)*m + cap - 1)//cap
    if exponents[:2] != (1, 1):
        if high-low > 100000:
            return None
        a, b = exponents[:2]
        for p in primes_between(low-1, high):
            if p not in keep and possible_low_deficit(m, sigma, p, a, b, k):
                keep.add(p)
        stats['mixed second blocks'] += 1
        return keep

    for delta in range(common, k, common):
        if delta % 36 not in (6, 30):
            continue
        upper = min(high, (sigma + isqrt(sigma*(sigma+deficit) + deficit*delta)) // deficit)
        if upper < low:
            continue
        if min(upper-low, (sigma//deficit)//isqrt(deficit//common)) > 350000:
            return None
        stats['prescribed deficit equations'] += 1
        for p, _ in integer_pairs(sigma, deficit, low, upper, -delta):
            if nextprime(p-1) == p:
                keep.add(p)
    return keep


def visit(blocks, m, sigma, exponents, stats, mixed_terminal=None):
    h = len(exponents)
    deficit = 2*m - sigma
    assert deficit > 0
    if mixed_terminal is not None and exponents in ((1, 2), (2, 1)):
        if mixed_terminal(blocks, m, sigma, exponents, stats):
            return
    stats['nodes'] += 1
    if h == 1:
        final_power(blocks, m, sigma, exponents[0], stats, eligible, terminal_for, inherited_profile)
        return
    low = max(blocks[-1][0] + 1, sigma//deficit + 1)
    if not possible(m, sigma, exponents, low):
        return
    first, last = low, (2*h*m-1)//deficit
    while first <= last:
        p = (first+last)//2
        if possible(m, sigma, exponents, p):
            first = p+1
        else:
            last = p-1
    high = last
    if exponents == (1, 1):
        high = min(high, (sigma + isqrt(sigma*(sigma+deficit)-1)) // deficit)
    if high < low:
        return

    result = limits(blocks, m, sigma, exponents)
    cap = 0
    common = gcd(sigma, 2*m)
    if result is not None:
        margin, gap, width, cap = result
        if common*width >= 2*h*m*gap and (sigma-m-margin)*(blocks[-1][0]+1) >= sigma:
            stats['packed'] += 1
            return
    if cap >= low and common*cap >= 2*(h-1)*m:
        low = cap+1
        stats['one block'] += 1
        if low > high:
            return
    if exponents == (1, 1):
        final_pair(blocks, m, sigma, low, high, stats, terminal_for)
        return
    keep = None
    if cap >= low and common*cap >= 2*(h-3)*m:
        keep = exceptional_first_primes(m, sigma, exponents, cap, low, min(cap, high), stats)
    if keep is not None:
        stats['two or three blocks'] += 1
        low = cap+1

    if blocks == OUTER:
        assert sorted(exponents) == [1, 1, 1, 2]
        assert low == m-10 and high == 1087512577
        stats['outer intervals'] += 1
        # Only the range [low, high] is deferred. All exceptions below cap are visited.
        primes = sorted(keep or ())
    elif keep is None:
        primes = primes_between(low-1, high)
    else:
        primes = sorted(keep.union(primes_between(low-1, high)))
    a = exponents[0]
    for p in primes:
        v = m*p**a
        new_sigma = sigma*sum(p**i for i in range(a+1))
        if new_sigma < 2*v:
            visit(blocks + ((p, a),), v, new_sigma, exponents[1:], stats, mixed_terminal)


def verify_position(position, mixed_terminal=None):
    assert 1 <= position <= 6
    exponents = tuple(2 if index == position else 1 for index in range(1, 7))
    m, sigma = block_values(BASE)
    assert (m, sigma) == (1155, 2304)
    # All divisors of this seed are proper divisors of each possible completion.
    hits = 1
    for d in range(1, m+1):
        if m % d == 0:
            hits |= hits << d
    assert all((hits >> e) & 1 for e in range(1, 2310) if e % 36 in (6, 30))
    assert nextprime(384) == 389 and not possible(m, sigma, exponents, 2309)
    stats = Counter()
    for p in primes_between(388, 2308):
        if not possible(m, sigma, exponents, p):
            continue
        stats['first primes'] += 1
        a = exponents[0]
        new_sigma = sigma*sum(p**i for i in range(a+1))
        v = m*p**a
        if new_sigma < 2*v:
            visit(BASE+((p, a),), v, new_sigma, exponents[1:], stats, mixed_terminal)
    assert stats['first primes'] == 266
    assert stats['outer intervals'] == int(position >= 3)
    if mixed_terminal is None:
        assert stats['nodes'] == (700861,704556,608060,1141256,48286332,48289008)[position-1]
    print('square position', position, dict(sorted(stats.items())), flush=True)
    return stats


if __name__ == '__main__':
    if len(sys.argv) == 2:
        verify_position(int(sys.argv[1]))
    else:
        assert len(sys.argv) == 1
        for position in range(1, 7):
            verify_position(position)
        from check_eleven_squarefree_outer import verify_outer
        verify_outer()
