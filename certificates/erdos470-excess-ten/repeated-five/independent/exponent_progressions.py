"""Independent support upper bounds when a given divisor divides a+1."""
from collections import deque
from itertools import count
from math import gcd, prod
from pathlib import Path
from runpy import run_path

methods = run_path(str(Path(__file__).with_name('required_primes.py')))
prime = methods['prime']
sliding_window = methods['sliding_window']

SHORT = [(5, 20), (6, 16), (12, 32), (15, 24), (30, 41), (36, 38)]
LONG = [(60, 112), (120, 118), (180, 132)]


def breadth_first(width, banned):
    """Use the 5-adic condition inside every upper bound and check explicit prime caps."""
    queue = deque([((), 1, 1)])
    visits = 0
    while queue:
        prefix, m, s = queue.popleft()
        visits += 1
        if 5*s > 8*m:
            return prefix, visits
        left = width - len(prefix)
        if not left:
            continue
        lower = prefix[-1] + 2 if prefix else 7
        upper = (8*m*left - 1) // (8*m - 5*s)
        eligible = (p for p in count(lower, 2)
                    if p not in banned and prime(p) and s % p
                    and gcd(m, p + 1) == 1 and s*(p + 1) % 25)
        pool = []
        def coordinate(index):
            while index >= len(pool):
                pool.append(next(eligible))
            return pool[index]
        i = 0
        while coordinate(i) <= upper:
            p = coordinate(i)
            used_five = s % 5 == 0
            numerator, denominator = 5*s, 8*m
            j = i
            retained = 0
            while retained < left:
                q = coordinate(j)
                j += 1
                if (q + 1) % 5 == 0:
                    if used_five:
                        continue
                    used_five = True
                numerator *= q + 1
                denominator *= q
                retained += 1
            if numerator <= denominator:
                break
            queue.append((prefix + (p,), m*p, s*(p + 1)))
            i += 1
    return None, visits


def forbidden(divisor):
    return {p for p in range(7, 258, 2) if prime(p) and pow(5, divisor, p) == 1}


def long_replay(divisor, width):
    banned = forbidden(divisor)
    print('divisor of a+1', divisor, 'forbidden primes up to 257', sorted(banned))
    for method in (sliding_window, breadth_first):
        result, visits = method(width, banned)
        assert result is None
        print(method.__name__, 'width at most', width, 'prefixes', visits, 'surplus supports', 0)
    witness, _ = sliding_window(width + 1, banned)
    assert witness is not None and len(witness) == width + 1
    m = prod(witness)
    s = prod(p + 1 for p in witness)
    assert len(set(witness)) == width + 1 and all(prime(p) and p >= 7 for p in witness)
    assert set(witness).isdisjoint(banned) and gcd(m, s) == 1 and s % 25
    assert 5*s > 8*m
    print('width', width + 1, 'compatible limiting-surplus support', witness)


if __name__ == '__main__':
    for divisor, width in SHORT:
        banned = forbidden(divisor)
        print('divisor of a+1', divisor, 'forbidden primes up to 257', sorted(banned))
        methods['verify'](width, banned)
    for divisor, width in LONG:
        long_replay(divisor, width)
