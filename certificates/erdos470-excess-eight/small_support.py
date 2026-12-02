"""Exhaust 3-divisible odd weird candidates of excess eight with at most K distinct primes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod

EXCESS = 8

@lru_cache(maxsize=100_000)
def prime(p):
    return p >= 3 and p % 2 == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))

@lru_cache(maxsize=100_000)
def sigma(p, exponent):
    return (p**(exponent + 1) - 1) // (p - 1)

def support_bound(bases, euler, stats, windows=None):
    support = prod(bases)
    if euler and gcd(euler + 1, support) > 1:
        return Fraction(0)

    def next_allowed(i, starting):
        p = bases[i]
        step = 4 if p == euler else 2
        exp = starting
        while gcd(sigma(p, exp), support) > 1:
            exp += step
        return exp

    def box(exponents, free):
        stats['exponent boxes'] += 1
        values = [p**a for p,a in zip(bases, exponents)]
        sums = [sigma(p,a) for p,a in zip(bases, exponents)]
        n, s = prod(values), prod(sums)
        if s >= 2*n:
            if euler and s == 2*n + EXCESS:
                raise ArithmeticError(('verify candidate', bases, exponents, n))
            # E(qd) = q E(d) + sigma(the cofactor coprime to q).
            # Any further allowed exponent increment now overshoots eight.
            assert all(s // sums[i] > EXCESS for i in free)
            return Fraction(0)
        upper = prod(Fraction(p, p-1) if i in free else Fraction(sums[i], values[i])
                     for i,p in enumerate(bases))
        if upper < 2:
            if windows is None:
                return upper
            # In a terminal extension q=h-8/D for exponent one,
            # and h<q<h+1 for higher exponents. h=R/(2-R), D=2n-s.
            d = 2*n - s
            low = max(bases[-1]+1, s//d - (0 if euler else EXCESS))
            high = (2*upper.denominator - 1)//(2*upper.denominator - upper.numerator)
            if low > high:
                return Fraction(0)
            if high - low <= 80:
                windows.append((low, high))
                return Fraction(0)
        i = min(free, key=lambda j: values[j]*bases[j])
        step = 4 if bases[i] == euler else 2
        successor = list(exponents)
        successor[i] = next_allowed(i, exponents[i] + step)
        return max(box(exponents, free-{i}), box(tuple(successor), free))

    first = tuple(next_allowed(i, 1 if p == euler else 2) for i,p in enumerate(bases))
    return box(first, frozenset(range(len(bases))))

def run(count):
    stats = Counter()
    def visit(bases, euler):
        left = count-len(bases)
        stats[len(bases)] += 1
        if left == 1:
            windows = []
            support_bound(bases, euler, stats, windows)
            seen = set()
            for low, high in windows:
                for p in range(low | 1, high+1, 2):
                    if p <= 7 or p in seen or not euler and p%12 != 1:
                        continue
                    seen.add(p)
                    if prime(p):
                        visit(bases+(p,), euler or p)
            return
        upper = support_bound(bases, euler, stats)
        if not left:
            return
        p = max(11, bases[-1]+2)
        while upper.numerator * p**left > 2*upper.denominator * (p-1)**left:
            if prime(p):
                visit(bases+(p,), euler)
                if not euler and p%12 == 1:
                    visit(bases+(p,), p)
            p += 2
    visit((3,), 0)
    print('K',count,'boxes',stats.pop('exponent boxes'),'supports',sorted(stats.items()),flush=True)

if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('K', type=int)
    args = parser.parse_args()
    if not __debug__ or args.K<2:
        parser.error('enable assertions and use K >= 2')
    run(args.K)
