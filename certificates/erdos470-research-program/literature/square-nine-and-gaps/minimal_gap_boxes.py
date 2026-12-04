"""Cover every odd support of a given rank and every positive exponent."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from math import isqrt
import json


@cache
def next_prime(p):
    q = p + 2
    while any(q % t == 0 for t in range(3, isqrt(q) + 1, 2)):
        q += 2
    return q


def evaluate(blocks):
    divisors = [1]
    for p, a, _ in blocks:
        divisors = [d * p ** j for d in divisors for j in range(a + 1)]
    weight = 0
    gap = 0
    for d in sorted(divisors):
        gap = max(gap, d - weight)
        weight += d
    n = max(divisors)
    deficiency = 2*n - weight
    assert 0 < deficiency and all(p**(a+1)*deficiency < 2*n for p, a, _ in blocks)
    return n, deficiency, gap


def search(rank):
    counts = Counter()
    leaves = []
    stack = [((), rank, 3)]
    while stack:
        blocks, remaining, q = stack.pop()
        counts['boxes'] += 1
        low_num = low_den = high_num = high_den = 1
        size = 1
        variables = []
        for i, (p, a, free) in enumerate(blocks):
            power = p ** a
            sigma = (power*p - 1) // (p-1)
            low_num *= sigma
            low_den *= power
            size = max(size, p*power)
            if free:
                high_num *= p
                high_den *= p-1
                variables.append((p*power, i))
            else:
                high_num *= sigma
                high_den *= power
        if low_num >= 2*low_den:
            counts['nondeficient'] += 1
            continue
        fresh = q
        for _ in range(remaining):
            high_num *= fresh
            high_den *= fresh - 1
            size = max(size, fresh*fresh)
            fresh = next_prime(fresh)
        if high_num*size <= 2*high_den*(size-1):
            counts['prime_power_obstruction'] += 1
            continue
        if remaining:
            variables.append((q*q, len(blocks)))
        if not variables:
            leaves.append(evaluate(blocks))
            continue
        _, i = min(variables)
        if i == len(blocks):
            successor = next_prime(q)
            stack.append((blocks, remaining, successor))
            stack.append((blocks+((q, 1, True),), remaining-1, successor))
        else:
            p, a, _ = blocks[i]
            for new_a, free in ((a+1, True), (a, False)):
                split = blocks[:i] + ((p, new_a, free),) + blocks[i+1:]
                stack.append((split, remaining, q))
    leaves.sort()
    return {'rank':rank, 'counts':dict(counts), 'survivors':len(leaves),
            'failures':[v for v in leaves if v[1] != v[2]], 'leaves':leaves}


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('rank', type=int)
    args = parser.parse_args()
    print(json.dumps(search(args.rank)))
