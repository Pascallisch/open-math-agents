"""Independent binary-exponent audit of the three five-free rank-six supports."""

from collections import Counter
import argparse
from functools import cache
from itertools import combinations
from math import gcd, prod
from sympy import isprime, nextprime, primerange


@cache
def power_block(p, e):
    x = p**e
    return x, (p * x - 1) // (p - 1)


def sat_fraction(ps):
    return prod(ps), prod(p - 1 for p in ps)


def allows_abundance(ps):
    a, b = sat_fraction(ps)
    return a > 2 * b


def small_supports():
    low = list(primerange(3, 32))
    high = list(primerange(32, 60))
    return [tuple(int(p) for p in s) for k in range(4) for s in combinations(low, k)
            if allows_abundance((*s, *high[:6 - k]))]


@cache
def successor(p):
    return int(nextprime(p))


def five_base_prefixes(s, fixed=(), first_floor=31):
    # All four-base partial saturations are deficient on the selected
    # families; the increasing enumeration for the fifth base terminates.
    fixed = dict(fixed)

    def exceeds_two(ps):
        num, den = 1, 1
        for p in ps:
            if p in fixed:
                d, n = power_block(p, fixed[p])
            else:
                n, d = p, p - 1
            num *= n
            den *= d
        return num > 2 * den

    first = []
    at = first_floor
    for _ in range(4 - len(s)):
        at = successor(at)
        first.append(at)
    assert not exceeds_two((*s, *first))

    def extend(current, previous):
        if len(current) == 5:
            yield current
            return
        p = successor(previous)
        while True:
            best = [p]
            for _ in range(5 - len(current)):
                best.append(successor(best[-1]))
            if not exceeds_two((*current, *best)):
                return
            yield from extend((*current, p), p)
            p = successor(p)

    yield from extend(s, first_floor)


def last_free_base(five, target, fixed=(), live_start=None):
    hits = set()
    stats = Counter()
    base_modulus = prod(p for p in five if target % p)
    fixed_bases = {p for p, _ in fixed}
    unc = (tuple((p, 1) for p in five if p not in fixed_bases)
           if live_start is None else tuple(live_start))
    assert {p for p, _ in unc} == set(five) - fixed_bases

    def visit(n, sn, assigned, live, external, modulus):
        stats['visits'] += 1
        if gcd(sn, modulus) > 1:
            return
        if not live and not external:
            if sn - 2 * n == target:
                hits.add(tuple(sorted(assigned)))
            return
        if len(live) == 1 and not external:
            p, low = live[0]
            coefficient = sn * p - 2 * n * (p - 1)
            constant = sn + target * (p - 1)
            if coefficient <= 0 or constant % coefficient:
                return
            power = constant // coefficient
            exponent = 0
            while power % p == 0:
                power //= p
                exponent += 1
            if power == 1 and exponent >= low:
                hits.add(tuple(sorted((*assigned, (p, exponent)))))
            return

        floor_n, floor_sigma = n, sn
        entries = []
        for p, e in live:
            v, s = power_block(p, e)
            while gcd(s, modulus) > 1:
                e += 1
                v, s = power_block(p, e)
            entries.append((p, e))
            floor_n *= v
            floor_sigma *= s
        excess = floor_sigma - 2 * floor_n
        if excess >= target:
            if excess == target and not external:
                hits.add(tuple(sorted((*assigned, *entries))))
            return
        if target == 2 and excess >= 0:
            return

        # Compare the saturation rational exactly. Exponents are partitioned
        # one at a time, always choosing the largest omitted tail 1/p^(e+1).
        a = sn * prod(p for p, _ in entries)
        b = 2 * n * prod(p - 1 for p, _ in entries)
        assert a != b
        if a < b:
            if not external:
                return
            low_p = max(five[-1] + 1, -((target - floor_sigma) // (-excess)))
            high_p = (b - 1) // (b - a)
            if high_p < low_p:
                return
            if high_p - low_p <= 8 or not entries:
                for p in primerange(low_p, high_p + 1):
                    p = int(p)
                    if target % p and sn % p == 0:
                        continue
                    visit(n, sn, assigned, (*entries, (p, 1)), False,
                          modulus * (p if target % p else 1))
                return
        if a > b and external and excess > 0:
            for p in primerange(five[-1] + 1, target // excess + 1):
                p = int(p)
                visit(n, sn, assigned, (*entries, (p, 1)), False,
                      modulus * (p if target % p else 1))
            return
        pos = min(range(len(entries)), key=lambda i:entries[i][0]**(entries[i][1] + 1))
        p, e = entries[pos]
        left = (*entries[:pos], *entries[pos + 1:])
        val, sig = power_block(p, e)
        visit(n * val, sn * sig, (*assigned, (p, e)), left, external, modulus)
        visit(n, sn, assigned, (*left, (p, e + 1)), external, modulus)

    start_n = prod(power_block(p, e)[0] for p, e in fixed)
    start_sigma = prod(power_block(p, e)[1] for p, e in fixed)
    visit(start_n, start_sigma, fixed, unc, True, base_modulus)
    for sol in hits:
        assert all(isprime(p) for p, _ in sol)
        assert prod(power_block(p, e)[1] for p, e in sol) - 2 * prod(p**e for p, e in sol) == target
    return hits, stats['visits']


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--five', action='store_true',
                        help='Verify the separate (3,5), (3,5,31), (3,5,29) families.')
    parser.add_argument('--fixed', type=int, choices=[7, 13],
                        help='Use the independent small-exponent reduction.')
    args = parser.parse_args()
    supports = small_supports()
    print('all 12 small supports', supports)
    assert len(supports) == 12
    inputs = [(3, 5), (3, 5, 31), (3, 5, 29)] if args.five else [s for s in supports if 5 not in s]
    fixed, first_floor = (), 31
    if args.fixed == 7:
        inputs, fixed = [(3, 5, 7)], ((3, 1),)
    if args.fixed == 13:
        inputs, fixed, first_floor = [(3, 5, 13)], ((3, 4), (5, 2), (13, 1)), 386
    for s in inputs:
        n = nodes = 0
        for f in five_base_prefixes(s, fixed, first_floor):
            hits, v = last_free_base(f, 2, fixed)
            assert not hits
            n += 1
            nodes += v
        print('support, five-base prefixes, binary visits, hits', s, n, nodes, 0, flush=True)
    if args.five or args.fixed:
        return
    fs = (3, 7, 11, 37, 41)
    for target, planted in [
        (302022, ((3, 3), (7, 2), (11, 1), (37, 1), (41, 1), (89, 1))),
        (37978206, ((3, 3), (7, 1), (11, 2), (37, 1), (41, 1), (47, 2))),
    ]:
        hits, nodes = last_free_base(fs, target)
        assert planted in hits
        print('positive control', target, len(hits), nodes, sorted(hits))


if __name__ == '__main__':
    main()
