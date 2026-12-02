"""Two exact support searches for the small primes forced by limiting abundance."""

from functools import lru_cache
from itertools import count, islice
from math import gcd, isqrt, prod


@lru_cache(maxsize=None)
def prime(number):
    return number >= 2 and all(number % i for i in range(2, isqrt(number) + 1))


def rational_bound(width, banned):
    """Use a finite bound on the next prime, then try the smallest odd primes."""
    visits = 0

    def descend(prefix, m, s, left):
        nonlocal visits
        visits += 1
        d = 8*m - 5*s
        if d < 0:
            return prefix
        if not left:
            return None
        assert d > 0
        ceiling = (8*m*left - 1) // d
        first = prefix[-1] + 2 if prefix else 7
        for p in range(first, ceiling + 1, 2):
            if p in banned or not prime(p):
                continue
            if s % p == 0 or gcd(m, p + 1) > 1 or s*(p + 1) % 25 == 0:
                continue
            optimistic_num, optimistic_den = 5*s*(p + 1), 8*m*p
            q = p
            for _ in range(left - 1):
                q += 2
                while q in banned or not prime(q):
                    q += 2
                optimistic_num *= q + 1
                optimistic_den *= q
            if optimistic_num <= optimistic_den:
                break
            found = descend(prefix + (p,), m*p, s*(p + 1), left - 1)
            if found is not None:
                return found
        return None

    result = descend((), 1, 1, width)
    return result, visits


def sliding_window(width, banned):
    """Bound all extensions by the successive primes compatible with this prefix."""
    visits = 0

    def descend(prefix, left):
        nonlocal visits
        visits += 1
        m = prod(prefix)
        s = prod(p + 1 for p in prefix)
        if 5*s > 8*m:
            return prefix
        if not left:
            return None
        first = prefix[-1] + 2 if prefix else 7
        pool = (p for p in count(first, 2)
                if p not in banned and prime(p) and s % p
                and gcd(m, p + 1) == 1 and s*(p + 1) % 25)
        window = list(islice(pool, left))
        while 5*s*prod(p + 1 for p in window) > 8*m*prod(window):
            found = descend(prefix + (window[0],), left - 1)
            if found is not None:
                return found
            window = window[1:] + [next(pool)]
        return None

    result = descend((), width)
    return result, visits


def verify(width, banned):
    for method in (rational_bound, sliding_window):
        missing, visits = method(width, banned)
        assert missing is None
        print(method.__name__, 'omitting', sorted(banned), 'width at most', width,
              'prefixes', visits, 'surplus supports', 0)
        witness, positive_visits = method(width + 1, banned)
        assert witness is not None and len(witness) == width + 1
        m, s = prod(witness), prod(p + 1 for p in witness)
        assert len(set(witness)) == len(witness) and all(prime(p) and p >= 7 for p in witness)
        assert set(witness).isdisjoint(banned) and gcd(m, s) == 1 and s % 25
        assert 5*s > 8*m
        print(method.__name__, 'width', width + 1, 'prefixes', positive_visits,
              'compatible limiting-surplus support', witness)


if __name__ == '__main__':
    for p, width in ((7, 14), (11, 19), (17, 14)):
        verify(width, {p})
