"""Reproduce both finite checks in the blind first-pass report, using Python 3."""
from collections import Counter
from functools import lru_cache
from itertools import count, islice
from math import isqrt, prod


@lru_cache(maxsize=None)
def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def compatible_primes(first, chosen):
    for q in count(first, 2):
        if is_prime(q) and all((q + 1) % p for p in chosen):
            yield q


def graph_search(k, exact=False):
    """Find the first compatible abundant, or enumerate all solutions with excess 2."""
    nodes = Counter()
    solutions = []

    def visit(chosen, a, b):
        remaining = k - len(chosen)
        nodes[remaining] += 1
        if remaining == 0:
            if a > 2*b:
                solutions.append(chosen)
            return
        if exact and a >= 2*b:
            return
        if exact and remaining == 1:
            q, r = divmod(a - 2, 2*b - a)
            if r == 0 and q > chosen[-1] and q % 2 and all((q + 1) % p for p in chosen) and is_prime(q):
                solutions.append((*chosen, q))
            return
        candidates = compatible_primes(chosen[-1] + 2 if chosen else 3, chosen)
        window = list(islice(candidates, remaining))
        while a * prod(p + 1 for p in window) > 2*b * prod(window):
            q = window[0]
            visit((*chosen, q), a*(q + 1), b*q)
            if solutions and not exact:
                return
            window = window[1:] + [next(candidates)]

    visit((), 1, 1)
    return solutions, sum(nodes.values()), nodes[1]


def deficient_prefixes(k):
    """Visit all relevant nondecreasing multisets of k-1 primes."""
    def visit(ps, a, b, last_power, power_sum):
        remaining = k - len(ps)
        if a >= 2*b:
            return
        if ps:
            p = ps[-1]
            repeated_power = last_power * p
            repeated_sigma = (a // power_sum) * (power_sum + repeated_power)
            if remaining == 1:
                repeated_excess = repeated_sigma - 2*b*p
                hi = (a - 1) // (2*b - a)
                if repeated_excess > 0 or hi > p:
                    yield ps, a, b, repeated_excess, hi
                return
            yield from visit((*ps, p), repeated_sigma, b*p, repeated_power, power_sum + repeated_power)
        for q in count(ps[-1] + 2 if ps else 3, 2):
            if a*(q + 1)**remaining <= 2*b*q**remaining:
                break
            if is_prime(q):
                yield from visit((*ps, q), a*(q + 1), b*q, q, q + 1)

    yield from visit((), 1, 1, 1, 1)


def semiperfect_search(k):
    totals = Counter()
    squarefree = Counter()
    for ps, a, b, repeated_excess, hi in deficient_prefixes(k):
        divisors = [1]
        for p, exponent in Counter(ps).items():
            divisors = [d * p**j for d in divisors for j in range(exponent + 1)]
        assert sum(divisors) == a
        bits = 1
        for d in divisors:
            bits |= bits << d
        packed = bits.to_bytes((a + 8) // 8, 'little')

        def has(target):
            return target >= 0 and bool(packed[target // 8] & (1 << (target % 8)))

        for q in range(ps[-1], max(hi, ps[-1]) + 1, 2):
            if not is_prime(q):
                continue
            target = repeated_excess if q == ps[-1] else a - (2*b-a)*q
            if target <= 0:
                continue
            assert target < a
            if has(target):
                category = 'prefix_only'
            else:
                # Every additional candidate is a proper divisor of b*q outside D(b).
                extra = [d*q for d in divisors if d != b and d*q not in divisors]
                category = 'one_extra' if any(has(target-x) for x in extra) else 'unresolved'
            totals[category] += 1
            if len(set((*ps, q))) == k:
                squarefree[category] += 1
    return totals, squarefree


if __name__ == '__main__':
    for k in range(2, 7):
        totals, squarefree = semiperfect_search(k)
        print('semiperfect', k, dict(totals), 'squarefree', dict(squarefree))
        assert not totals['unresolved']
    for k in range(1, 23):
        answers, nodes, _ = graph_search(k)
        assert bool(answers) == (k == 22)
        print('compatible abundant', k, nodes, answers)
    for k in (22, 23, 24):
        answers, nodes, terminal = graph_search(k, exact=True)
        assert not answers
        print('exact excess two', k, nodes, terminal, answers)
