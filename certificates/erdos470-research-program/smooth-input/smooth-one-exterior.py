"""Prove the one-exterior-prime theorem using exact arithmetic and static omissions.

By default the script constructs omissions. Supply --table NAME to use an existing
ASCII or gzip-compressed table instead, or --write NAME to save generated rows.
"""
from __future__ import annotations
import argparse
import gzip
from collections import Counter
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import count
from math import ceil, gcd, isqrt, prod
from pathlib import Path

PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def sigma_local(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def sigma_core(exponents):
    return prod(sigma_local(p, e) for p, e in zip(PRIMES, exponents))


def value(exponents):
    return prod(p**e for p, e in zip(PRIMES, exponents))


def children(upper, exponents, active):
    power, j = min((PRIMES[i] ** (exponents[i] + 1), i) for i in active)
    yield (upper * Fraction(power - 1, power), exponents, tuple(i for i in active if i != j))
    raised = list(exponents)
    raised[j] += 1
    yield (upper, tuple(raised), active)


def deficient_boxes():
    def walk(box):
        upper, exponents, _ = box
        if upper <= 2:
            assert upper < 2
            yield box
        elif sigma_core(exponents) < 2 * value(exponents):
            for child in children(*box):
                yield from walk(child)
    box = (prod(Fraction(p, p-1) for p in PRIMES), (0,) * len(PRIMES), tuple(range(len(PRIMES))))
    return sorted(walk(box), reverse=True)


@cache
def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))


def proper_interval(exponents):
    divisors = [1]
    for p, e in zip(PRIMES, exponents):
        divisors = [n * p**k for n in divisors for k in range(e + 1)]
    divisors.sort()
    attainable = 1
    total = 0
    for i, coin in enumerate(divisors[:-1]):
        if total > 12000:
            break
        attainable |= attainable << coin
        total += coin
        if total < 512:
            continue
        fringe = (((1 << (total // 2 + 1)) - 1) & ~attainable).bit_length()
        if fringe > total // 4:
            continue
        running = total
        for d in divisors[i+1:-1]:
            if d > running - 2 * fringe + 1:
                break
            running += d
        else:
            assert running == sigma_core(exponents) - value(exponents)
            return fringe, attainable
    return None


def uniform_interval(exponents, active):
    answer = proper_interval(exponents)
    if answer is None:
        return None
    fringe, attainable = answer
    h, sigma = value(exponents), sigma_core(exponents)
    width_ratio = Fraction(sigma - h - 2 * fringe + 1, h)
    for j in active:
        p = PRIMES[j]
        u = h // p**exponents[j]
        sigma_u = sigma // sigma_local(p, exponents[j])
        if width_ratio + p * (Fraction(sigma_u, u) - 1) < 1:
            return None
        least = min((q for k, q in enumerate(PRIMES) if k != j and
                     (exponents[k] or k in active)), default=h+1)
        tail = Fraction(sigma_u, u) - 1
        for t in range(2, ceil(p / width_ratio) + 1):
            if u % t == 0:
                tail -= Fraction(1, t)
            if t >= least and Fraction(1, t) - tail > width_ratio / p:
                return None
    fixed_sigma = prod(sigma_local(p, e) for i, (p, e) in enumerate(zip(PRIMES, exponents))
                       if i not in active)
    common = gcd(h, fixed_sigma)
    holes = [n for n in range(common, fringe, common) if not (attainable >> n) & 1]
    return fringe, holes


def small_fringe(box, holes, stats):
    upper, exponents, active = box
    h, sigma, target = value(exponents), sigma_core(exponents), max(holes)
    deficiency = 2 * h - sigma
    stats['small-excess boxes'] += 1
    lower_q = max(32, (sigma - target + deficiency - 1) // deficiency)
    cap = 2 / (2 - upper)
    upper_q = (cap.numerator - 1) // cap.denominator
    if lower_q > upper_q:
        return
    def possibly_hits(q):
        if not prime(q) or upper * q <= 2 * (q - 1):
            return False
        for a in count(1):
            power = q**a
            divisor_sum = (q * power - 1) // (q - 1)
            lowest = sigma * divisor_sum - 2 * h * power
            if lowest > target:
                return False
            if upper * divisor_sum <= 2 * power:
                continue
            if active:
                return True
            assert lowest not in holes, (exponents, q, a, lowest)
            if lowest >= 0:
                assert sigma > target
                return False
    if upper_q - lower_q <= 11 and not any(possibly_hits(q) for q in range(lower_q, upper_q + 1)):
        return
    assert active
    for child in children(*box):
        small_fringe(child, holes, stats)


def finite_small_cores(box, fringe):
    upper, exponents, active = box
    cap = int(2 / (2 - upper))
    limit = (cap * fringe + 2 * fringe) * 37 // 35
    e = list(exponents)
    def short(i, h):
        if h > limit:
            return
        if i < len(active):
            j = active[i]
            while h <= limit:
                yield from short(i+1, h)
                h *= PRIMES[j]
                e[j] += 1
            e[j] = exponents[j]
            return
        sigma = sigma_core(e)
        ratio = Fraction(sigma, h)
        for q in range(37, int(2 / (2 - ratio)) + 1, 2):
            if prime(q) and q * fringe > sigma - h - 2 * fringe + 1:
                yield (ratio, tuple(e), ()), q
    yield from short(0, value(exponents))


class Certificates:
    def __init__(self, filename=None):
        self.rows = {}
        self.used = set()
        self.input = filename is not None
        if filename:
            opener = gzip.open if str(filename).endswith('.gz') else open
            with opener(filename, 'rt') as stream:
                for line in stream:
                    n, *ds = map(int, line.split())
                    assert n not in self.rows
                    self.rows[n] = ds
        else:
            spec = spec_from_file_location('smooth_input_fast', Path(__file__).with_name('smooth-input-fast.py'))
            module = module_from_spec(spec)
            spec.loader.exec_module(module)
            self.solve = module.solve

    def omission(self, w, s, pp, pows):
        if w not in self.rows:
            assert not self.input
            self.rows[w] = self.solve(w, pows, s - 2*w, pp)
        coins = self.rows[w]
        assert coins is not None and sum(coins) == s-2*w and len(coins) == len(set(coins))
        assert all(0 < c < w and w % c == 0 for c in coins)
        self.used.add(w)

    def save(self, filename):
        with open(filename, 'w') as stream:
            for w, coins in sorted(self.rows.items()):
                print(w, *coins, file=stream)


def ordinary_tree(box, q, table, stats):
    upper, exponents, active = box
    primes = PRIMES + (q,)
    powers = tuple(p**e for p, e in zip(PRIMES, exponents)) + (q,)
    def visit(n, sigma, upper, powers, active):
        stats['ordinary nodes'] += 1
        if upper <= 2:
            return
        if sigma >= 2*n:
            w, s, factors = n, sigma, list(powers)
            for i in reversed(range(len(primes))):
                p = primes[i]
                while factors[i] > 1:
                    local = (p*factors[i]-1)//(p-1)
                    if s*(local-1) < 2*w*local:
                        break
                    factors[i] //= p
                    w //= p
                    s = s//local * ((local-1)//p)
            assert n % w == 0
            if s > 2*w:
                table.omission(w, s, primes, factors)
            else:
                assert s == 2*w
            return
        power, j = min((primes[i]*powers[i], i) for i in active)
        visit(n, sigma, upper*Fraction(power-1, power), powers, tuple(i for i in active if i != j))
        p = primes[j]
        raised = list(powers)
        raised[j] *= p
        visit(n*p, sigma//((power-1)//(p-1))*((p*power-1)//(p-1)), upper, raised, active)
    visit(prod(powers), sigma_core(exponents)*(q+1), upper*Fraction(q,q-1), powers, active+(len(PRIMES),))


def check(box, table, stats, depth=0):
    upper, exponents, active = box
    cap = int(2/(2-upper))
    if cap < 37:
        stats['saturation'] += 1
        return
    answer = uniform_interval(exponents, active)
    if answer is None:
        if depth < 8 and active:
            stats['core splits'] += 1
            for child in children(*box):
                check(child, table, stats, depth+1)
        else:
            stats['ordinary fallback boxes'] += 1
            for q in range(37, cap+1, 2):
                if prime(q):
                    ordinary_tree(box, q, table, stats)
        return
    fringe, holes = answer
    stats['uniform intervals'] += 1
    if holes:
        small_fringe(box, holes, stats)
    for fixed, q in finite_small_cores(box, fringe):
        stats['small core and exterior prime'] += 1
        ordinary_tree(fixed, q, table, stats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--table')
    group.add_argument('--write')
    args = parser.parse_args()
    table = Certificates(args.table)
    stats = Counter()
    boxes = deficient_boxes()
    assert len(boxes) == 1653
    for box in boxes:
        check(box, table, stats)
    assert table.used == set(table.rows)
    if args.write:
        table.save(args.write)
    print('31-smooth deficient boxes', len(boxes))
    print('cover statistics', dict(stats))
    print('distinct ordinary omitted-sum witnesses', len(table.rows))

if __name__ == '__main__':
    main()
