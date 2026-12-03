"""Certify all nondeficient seven-prime numbers coprime to 2, 5, 7 and 11."""
from argparse import ArgumentParser
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json


@cache
def block(p, a):
    value = p**a
    return value, (value * p - 1) // (p - 1)


def divisors_up_to(primes, exponents, limit):
    values = [1]
    for p, a in zip(primes, exponents):
        previous = values[:]
        for j in range(1, a + 1):
            power = p**j
            if power > limit:
                break
            values.extend(d * power for d in previous if d * power <= limit)
    return sorted(values)


def omit(primes, exponents, n, excess):
    if excess == 0:
        return []
    divisors = divisors_up_to(primes, exponents, min(excess, n - 1))
    for cap in (1000, 20_000, 300_000):
        reachable = [1]
        total = 0
        for d in divisors:
            if total + d > cap:
                break
            reachable.append(reachable[-1] | reachable[-1] << d)
            total += d
        count = len(reachable) - 1
        target = excess
        chosen = []
        for d in reversed(divisors[count:]):
            if target <= total and reachable[-1] >> target & 1:
                break
            if d <= target:
                chosen.append(d)
                target -= d
        if target > total or not (reachable[-1] >> target & 1):
            continue
        for j in range(count, 0, -1):
            if not (reachable[j - 1] >> target & 1):
                target -= divisors[j - 1]
                chosen.append(divisors[j - 1])
        assert target == 0 and len(set(chosen)) == len(chosen)
        assert sum(chosen) == excess and all(0 < d < n and n % d == 0 for d in chosen)
        return sorted(chosen)
    raise ArithmeticError(('unresolved nondeficient corner', primes, exponents, n, excess))


def build(primes):
    records = {}
    boxes = 0

    def split(exponents, free):
        nonlocal boxes
        boxes += 1
        blocks = [block(p, a) for p, a in zip(primes, exponents)]
        n = prod(v for v, _ in blocks)
        sigma = prod(s for _, s in blocks)
        if sigma >= 2 * n:
            reduced = list(exponents)
            for i, p in enumerate(primes):
                while reduced[i] > 1:
                    new = sigma // block(p, reduced[i])[1] * block(p, reduced[i] - 1)[1]
                    if new < 2 * (n // p):
                        break
                    n, sigma = n // p, new
                    reduced[i] -= 1
            key = tuple(reduced)
            if key not in records:
                records[key] = {'e': reduced, 'omit': omit(primes, reduced, n, sigma - 2*n)}
            return
        top = prod(p if i in free else s for i, (p, (_, s)) in enumerate(zip(primes, blocks)))
        bottom = prod(p-1 if i in free else v for i, (p, (v, _)) in enumerate(zip(primes, blocks)))
        if top <= 2*bottom:
            return
        i = min(free, key=lambda j: primes[j] ** (exponents[j] + 1))
        split(exponents, free - {i})
        lifted = list(exponents)
        lifted[i] += 1
        split(lifted, free)

    split([1]*7, set(range(7)))
    return boxes, [records[e] for e in sorted(records)]


def run(output):
    allowed = [p for p in range(3, 76, 2) if gcd(p,385)==1
               and all(p % q for q in range(2,isqrt(p)+1))]
    six = allowed[:6]
    numerator, denominator = prod(six), prod(p-1 for p in six)
    assert 0 < 2*denominator - numerator and 2*denominator < 76*(2*denominator - numerator)
    supports = [s for s in combinations(allowed,7) if prod(s) > 2*prod(p-1 for p in s)]
    all_rows = []
    total = nodes = 0
    for primes in supports:
        boxes, rows = build(primes)
        total += len(rows)
        nodes += boxes
        print(*primes, 'cores',len(rows),'boxes',boxes,flush=True)
        all_rows.append({'primes':primes,'cores':rows})
    output.write_text(json.dumps(all_rows,separators=(',',':'))+'\n')
    print('supports',len(supports),'semiperfect cores',total,'lower boxes',nodes)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
