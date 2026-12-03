"""Enumerate three unrestricted final primes after a product of primes at most 97."""
from bisect import bisect_right
from collections import Counter
from itertools import count
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import json

folder = Path(__file__).resolve().parent
sieve = run_path(str(folder.parent / 'large-bases/by_prime.py'))['sieve']
ceiling = 97
least_large = 223


def index_bound(B, V):
    """Uniform upper bound on the index of a deficient 3^a B, for a >= 2."""
    step = 3*V - 4*B
    assert step
    if step < 0:
        return 3*V, 2*B
    x = 9
    while 3*x*step < V:
        x *= 3
    return (3*x-1)*V, 2*x*B


def small_cores(ceiling=ceiling):
    primes = sieve(ceiling)
    def visit(B, V, factors, start):
        if gcd(B, V) > 1 or V % 9 == 0 or 13*V >= 18*B:
            return
        k = len(factors) + 3
        allowed = k > 10 or (k == 10 and
                  (factors[:3] in ((7, 11, 19), (7, 11, 31)) or factors[:4] == (7, 19, 29, 31)))
        n, d = index_bound(B, V)
        if allowed and n*(least_large+1)**3 > 2*d*least_large**3:
            low = least_large
            high = 7*n // (2*d - n) + 1
            while high-low > 1:
                mid = (low+high)//2
                if n*(mid+1)**3 > 2*d*mid**3:
                    low = mid
                else:
                    high = mid
            yield B, V, factors, low
        for j in range(start, len(primes)):
            p = primes[j]
            yield from visit(B*p, V*(p+1), factors+(p,), j+1)
    yield from visit(1, 1, (), 0)


def search():
    assert not (folder/'ALERT.json').exists()
    cores = list(small_cores())
    firsts = sieve(max(row[3] for row in cores))
    rows = []
    for B, V, factors, limit in cores:
        for r in firsts:
            if r < least_large:
                continue
            if r > limit:
                break
            H, S = B*r, V*(r+1)
            if gcd(H, S) > 1 or S % 9 == 0 or 13*S >= 18*H:
                continue
            n, d = index_bound(H, S)
            limit_p = (n+isqrt(2*d*n)) // (2*d-n)
            if r < limit_p:
                rows.append((H, S, factors, r, limit_p))
    primes = sieve(max(row[4] for row in rows))
    checks = Counter()
    for B, V, factors, r, limit in rows:
        for p in primes[bisect_right(primes, r):bisect_right(primes, limit)]:
            H, S = B*p, V*(p+1)
            if gcd(H, S) > 1 or S % 9 == 0:
                continue
            checks['eligible_penultimate'] += 1
            C = 3*S - 4*H
            max_x = (S-1)//C if C > 0 else S*((3*S-1)//(-C)+1)+12
            X = 9
            for a in count(2):
                if X > max_x:
                    break
                checks['exact_quotients'] += 1
                q, rem = divmod(3*S*X-S-12, S-C*X)
                if rem == 0 and q > p:
                    checks['integral_terminals'] += 1
                    assert ((3*X-1)//2)*S*(q+1) == 2*X*H*q + 6
                    (folder/'ALERT.json').write_text(json.dumps(dict(a=a, small=factors, r=r, p=p, q=str(q), n=str(X*H*q)))+'\n')
                    raise ArithmeticError('Check the integral terminal in ALERT.json for primality.')
                X *= 3
    print('cutoff', ceiling, 'first large prime at least', least_large, 'small cores', len(cores),
          'extended cores', len(rows), 'largest penultimate bound', max(row[4] for row in rows))
    print('eligible penultimate primes', checks['eligible_penultimate'], 'exact quotients',
          checks['exact_quotients'], 'integral terminals', checks['integral_terminals'])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    search()
