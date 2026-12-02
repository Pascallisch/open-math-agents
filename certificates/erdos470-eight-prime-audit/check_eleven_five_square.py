"""Exclude 5 as the only repeated prime at eleven factors, counted with multiplicity."""

from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / 'erdos470-coprime-to-six'))
from check_distinct_range import prime_list
from check_eleven_no7 import visit
from check_factor_bound import integer_pairs

CORE = ((3, 1), (5, 2), (7, 1))
M, S = 525, 992
FANG_LIMIT = 10**28
SIEVE_LIMIT = 3_000_000


def wide_factors():
    data = json.loads(Path(__file__).with_name('eleven-five-square-factors.json').read_text())
    proofs = {p: (witness, factors) for p, witness, factors in data['prime_proofs']}

    @lru_cache(None)
    def prove(p):
        if p < 10**6:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[p]
        assert all(1 < q < p for q in factors) and prod(factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in set(factors):
            prove(q)
            assert gcd(pow(witness, (p - 1) // q, p) - 1, p) == 1

    checked = {}
    for k, factors in data['factorizations']:
        assert k not in checked and prod(factors) == k
        for p in set(factors):
            prove(p)
        checked[k] = factors
    return checked


def pairs(sigma, deficit, excess, low, high, factors, used, stats):
    common = gcd(sigma, deficit)
    s, d, e = sigma // common, deficit // common, excess // common
    split = min(high + 1, low + max(1, (s // d) // isqrt(d)))
    work = split - low
    if split <= high:
        def sum_bound(x):
            return x + (s * (x + 1) - e) // (d * x - s)

        work += max(0, max(sum_bound(split), sum_bound(high)) - 2 * split) // d + 1
    if work < 500000:
        stats['scanned pair equations'] += 1
        yield from integer_pairs(sigma, deficit, low, high, excess)
        return
    k = s * (s + d) - d * e
    used.add(k)
    stats['factored pair equations'] += 1
    divisors = [1]
    for p, exponent in Counter(factors[k]).items():
        divisors = [x * p**i for x in divisors for i in range(exponent + 1)]
    for a in divisors:
        b = k // a
        if a >= b:
            continue
        p, rem_p = divmod(a + s, d)
        q, rem_q = divmod(b + s, d)
        if rem_p == rem_q == 0 and low <= p <= high:
            yield p, q


def check_pair(m, sigma, deficit, excess, low, factors, used, stats):
    high = (sigma + isqrt(sigma * (sigma + deficit) - deficit * excess)) // deficit
    if high < low:
        return

    def size_test(x):
        return m * sigma * x * (x + 1) - FANG_LIMIT * (deficit * x - sigma)

    if size_test(low) < 0:
        return
    if size_test(high) < 0:
        a = m * sigma
        b = FANG_LIMIT * deficit - a
        discriminant = b*b - 4*a*sigma*FANG_LIMIT
        root = isqrt(discriminant)
        high = (b - root - int(root*root != discriminant)) // (2*a)
    if high >= low:
        for p, q in pairs(sigma, deficit, excess, low, high, factors, used, stats):
            assert m*p*q < FANG_LIMIT, (m, p, q, excess)


def search(tail, m, sigma, remaining, excess, primes, factors, used, stats, starts):
    deficit = 2*m - sigma
    assert deficit > 0 and remaining >= 2
    if excess % gcd(2*m, sigma):
        return
    last = tail[-1] if tail else 7
    low = max(last, sigma // deficit) + 1
    k = low**(remaining - 1)
    j = (low + 1)**(remaining - 1)
    h = 2*m*k - sigma*j
    if h > 0 and m*sigma*j*k < FANG_LIMIT*h:
        return
    stats[f'nodes with {remaining} factors remaining'] += 1
    if remaining == 2:
        check_pair(m, sigma, deficit, excess, low, factors, used, stats)
        return

    lo, hi = low, 2*remaining*m // deficit + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if sigma * (mid + 1)**remaining > 2*m*mid**remaining:
            lo = mid + 1
        else:
            hi = mid
    high = lo - 1
    if high < low:
        return
    assert high <= SIEVE_LIMIT
    for i in range(bisect_left(primes, low), bisect_right(primes, high)):
        assert i + remaining <= len(primes)
        smallest = primes[i:i + remaining]
        if sigma * prod(q + 1 for q in smallest) <= 2*m*prod(smallest):
            break
        p = primes[i]
        if not tail:
            starts.append(p)
        search(tail + (p,), m*p, sigma*(p + 1), remaining - 1, excess, primes, factors, used, stats, starts)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert M == 3 * 5**2 * 7 and S == 4 * 31 * 8 and S % 4 == 0
    intervals = Counter()
    visit(CORE, M, S, 7, intervals, set(), frozenset(), lambda e: e > 0 and e % 4 == 2 and e not in (2, 14))
    print('General intervals', dict(sorted(intervals.items())), flush=True)
    factors = wide_factors()
    used = set()
    primes = prime_list(SIEVE_LIMIT)
    for excess in (2, 14):
        allowed = [p for p in primes if p > 7 and excess % gcd(2*M*p, S*(p + 1)) == 0]
        counts, starts = Counter(), []
        search((), M, S, 7, excess, allowed, factors, used, counts, starts)
        print('Excess', excess, 'first primes', starts, 'checks', dict(sorted(counts.items())), flush=True)
    assert used == set(factors)


if __name__ == '__main__':
    verify()
