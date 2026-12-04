"""Upper-bound the contribution of small cofactor primes in the pure order-three family."""
from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
import json

SCALE = 10**15


def primes_upto(n):
    flags = bytearray([1]) * (n + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def stripes(bound, sieve_limit, has_thirteen):
    result = []
    for p in primes_upto(max(isqrt(bound), sieve_limit)):
        if p <= 3:
            continue
        inverse = pow(12, -1, p)
        if p*p <= bound:
            # q=12i+11 is an ordinary composite starting at q>=p².
            result.append((p, -11*inverse % p, max(0, (p*p) // 12)))
        if (p <= sieve_limit and p % 12 == 7) or (has_thirteen and p == 13):
            roots = [a for a in range(p) if (a*a+a+1) % p == 0]
            assert len(roots) == 2
            for a in roots:
                result.append((p, (a-11)*inverse % p, 0))
    return result


def prime_sum(bound, sieve_limit, has_thirteen=False):
    marks = stripes(bound, sieve_limit, has_thirteen)
    end = max(0, (bound-11)//12+1)
    count = weight = 0
    first = []
    for start in range(0, end, 500000):
        stop = min(start+500000, end)
        block = bytearray([1]) * (stop-start)
        for p, residue, minimum in marks:
            lower = max(start, minimum)
            slot = lower+(residue-lower) % p
            if slot < stop:
                block[slot-start::p] = bytes((stop-1-slot)//p + 1)
        index = block.find(1)
        while index >= 0:
            q = 12*(start+index)+11
            count += 1
            weight += (SCALE+q-2)//(q-1)
            if len(first) < 10:
                first.append(q)
            index = block.find(1, index+1)
    return count, weight, first


def lower_log_ratio(profile):
    # Each ratio is 2 divided by an upper bound for the core index.
    ratios = {'pure': Fraction(5329,3602), 'thirteen': Fraction(16,13),
              'large': Fraction(80,61)}
    ratio = ratios[profile]
    x = (ratio-1)/(ratio+1)
    return 2 * sum(x**k/k for k in range(1, 16, 2))


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('bound', type=int)
    parser.add_argument('sieve_limit', type=int)
    parser.add_argument('profile', choices=('pure','thirteen','large'), default='pure', nargs='?')
    a = parser.parse_args()
    assert a.bound >= 23 and a.sieve_limit >= 7
    count, weight, first = prime_sum(a.bound, a.sieve_limit, a.profile=='thirteen')
    threshold = a.bound * (lower_log_ratio(a.profile)-Fraction(weight, SCALE))
    lower = max(0, threshold.numerator//threshold.denominator+1)
    print(json.dumps(dict(bound=a.bound, sieve_limit=a.sieve_limit, profile=a.profile, count=count,
                          scale=SCALE, weight=weight, first=first, primes_above=lower)))
