"""Exact bounds and cubic characters for the stationary inverse equation."""
from collections import Counter
import gzip
import json
from math import gcd, prod
from pathlib import Path
from sympy import isprime
from cofactor_pair_window import primes


HERE = Path(__file__).parent
V = 3003**2
X = 22022
K = X - 1
SCALE = 1 << 192


def ceiling(numerator, denominator):
    return -(-numerator // denominator)


def pool():
    possible = primes(V + 1, 10**7)
    rows = []
    with gzip.open(HERE / 'cofactor-stationary-inputs-10m.jsonl.gz', 'rt') as source:
        for t in possible:
            if t % 3 == 1:
                continue
            base, card = json.loads(next(source))
            assert t == base
            phi = t*t + t + 1
            if isinstance(card, int):
                assert isprime(card) and phi % card == 0
                assert pow(182, (card - 1) // 2, card) != 1
            else:
                assert phi == prod(l**e for l, e in card)
                assert all(isprime(l) and pow(182, (l - 1) // 2, l) == 1 for l, e in card)
                rows.append((t, {l for l, _ in card}))
        assert not source.readline()
    return len(possible), rows


def build_bounds(rows):
    minima_low = [SCALE]
    minima_high = [SCALE]
    maxima_low = [SCALE]
    maxima_high = [SCALE]
    for p, _ in rows:
        phi = p*p + p + 1
        minima_low.append(minima_low[-1] * phi // (p*p))
        minima_high.append(ceiling(minima_high[-1] * phi, p*p))
        maxima_low.append(maxima_low[-1] * p // (p - 1))
        maxima_high.append(ceiling(maxima_high[-1] * p, p - 1))
    def interval(first, stop):
        low = SCALE * minima_low[stop] // minima_high[first]
        high = ceiling(SCALE * maxima_high[stop], maxima_low[first])
        return X * SCALE - K * high, X * SCALE - K * low
    return interval


def first_true(first, stop, predicate):
    while first < stop:
        middle = (first + stop) // 2
        if predicate(middle):
            stop = middle
        else:
            first = middle + 1
    return first


def character_tables(rows):
    local_primes = sorted({l for _, factors in rows for l in factors if l <= 1000})
    tables = []
    for l in local_primes:
        count = [0]
        products = [1]
        for t, factors in rows:
            count.append(count[-1] + (l in factors))
            products.append(products[-1] * (t*t % l) % l)
        tables.append((l, count, products))
    return tables


def active_rows(tables, first, stop):
    active = []
    for l, count, products in tables:
        if count[first] != count[stop]:
            coefficient = X * products[stop] * pow(products[first], -1, l) % l
            active.append((l, coefficient))
    return active


def exponents_after_rows(q, active, planted=False):
    exponents = {0, 1, 2}
    for l, coefficient in active:
        if q % l == 0:
            return set()
        target = coefficient * q*q % l if planted else 1
        power = (l - 1) // 3
        old = pow(coefficient, power, l)
        terminal = pow(q, power, l)
        required = pow(target, power, l)
        exponents = {e for e in exponents if old * pow(terminal, e, l) % l == required}
        if not exponents:
            break
    return exponents


def main():
    total_inputs, rows = pool()
    bounds = build_bounds(rows)
    tables = character_tables(rows)
    count = Counter()
    largest_integer = 0
    widest_interval = 0
    sizes = []
    survivors = []
    control = None
    n = len(rows)
    for first in range(n):
        def sufficiently_large(stop):
            low, _ = bounds(first, stop)
            return low * (V + 1) <= X * SCALE
        def definitely_too_abundant(stop):
            _, high = bounds(first, stop)
            return high <= 0
        before = first_true(first + 1, n + 1, sufficiently_large)
        after = first_true(before, n + 1, definitely_too_abundant)
        count['quotient_below_minimum'] += before - first - 1
        count['too_abundant'] += n + 1 - after
        for stop in range(before, after):
            low, high = bounds(first, stop)
            assert high >= low > 0
            left = max(V + 1, X * SCALE // high)
            right = X * SCALE // low
            assert left <= right
            count['possible_supports'] += 1
            count['covered_integers'] += right - left + 1
            widest_interval = max(widest_interval, right - left + 1)
            largest_integer = max(largest_integer, right)
            sizes.append(stop - first)
            active = active_rows(tables, first, stop)
            for q in range(left | 1, right + 1, 2):
                if not isprime(q):
                    continue
                count['prime_pairs_tested'] += 1
                surviving = exponents_after_rows(q, active)
                if surviving:
                    survivors.append([first, stop, q, sorted(surviving)])
                if control is None:
                    planted = exponents_after_rows(q, active, planted=True)
                    assert 2 in planted
                    control = [first, stop, q, len(active), sorted(planted)]
    total = n * (n + 1) // 2
    assert count['quotient_below_minimum'] + count['possible_supports'] + count['too_abundant'] == total
    assert control is not None
    print(json.dumps(dict(primes_tested=total_inputs, eligible=n,
                          distinct_rows=len(tables), windows=total, counts=dict(count),
                          relevant_ranks=[min(sizes), max(sizes)],
                          largest_integer=largest_integer, widest_interval=widest_interval,
                          survivors=survivors, planted=control),
                     separators=(',', ':')))


if __name__ == '__main__':
    main()
