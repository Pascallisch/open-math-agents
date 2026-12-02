"""Test every exposed divisor, and every divisor when fully factored, of each input terminal constant."""
from collections import Counter
from hashlib import sha256
from math import prod
import sys

from flint import fmpz

A = 498_377_838_675_786_207_060_915_531
B = 498_377_838_675_786_207_060_531_200


def check(rows):
    counts = Counter()
    completed = sha256()
    previous = 0
    for line in rows:
        u, deficit, b, constant, _, _ = map(int, line.split())
        assert u > previous and u % 6 == 1 and fmpz(u).is_prime()
        previous = u
        assert b == B*(u+1) and deficit == A*u-b
        assert constant == A*u*b-deficit
        factors = fmpz(constant).factor(trial_limit=1_000)
        assert prod(int(p)**e for p, e in factors) == constant
        divisors = [1]
        for p, e in factors:
            assert p > 1 and e > 0
            divisors = [d*int(p)**k for d in divisors for k in range(e+1)]
        counts['u'] += 1
        counts['divisors identified'] += len(divisors)
        if all(p.is_prime() for p, e in factors):
            counts['fully factored'] += 1
            completed.update((str(u) + '\n').encode())
        for j in divisors:
            if j*j >= constant or (j+b) % deficit or (constant//j+b) % deficit:
                continue
            v = (j+b)//deficit
            w = (constant//j+b)//deficit
            if not (u<v<w and v%6 == w%6 == 1):
                continue
            assert (deficit*v-b)*(deficit*w-b) == constant
            counts['integer pairs'] += 1
            print('integer pair', u, v, w, flush=True)
    assert counts['u'] == 18_605, 'Incomplete fourth-prime stream'
    print('trial primes', 1000, 'counts', dict(counts), 'sha256 complete u list', completed.hexdigest())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(sys.stdin)
