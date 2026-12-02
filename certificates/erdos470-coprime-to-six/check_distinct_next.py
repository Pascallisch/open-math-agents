"""Check 2,300,000 <= p < 2,800,000 using the split proof in distinct-next.md."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_distinct_split import M, S, far_products, prime_list


def check_narrow(native, parameters, counts, wide_check=None):
    run = subprocess.run([str(native.resolve())], input='\n'.join(parameters) + '\n',
                         text=True, check=True, capture_output=True)
    reported_counts = False
    for line in run.stdout.splitlines():
        kind, *values = line.split()
        if kind == 'COUNTS':
            assert not reported_counts and len(values) == 3
            counts.update(dict(zip(('narrow_pairs', 'near_odd', 'pair_products'), map(int, values))))
            reported_counts = True
        elif kind == 'CHECK':
            p, q, h, product, quotient = map(int, values)
            assert quotient * S * (p + 1) * (q + 1) == 2 * M * p * q * product + 10
            pair_sum = quotient - product - 1
            delta = pair_sum**2 - 4 * product
            if delta >= 0:
                root = isqrt(delta)
                assert (root * root != delta or (pair_sum - root) % 2 or
                        not 2 * h <= pair_sum - root < pair_sum + root), (p, q, product)
        elif kind == 'WIDE' and wide_check is not None:
            p, q = map(int, values)
            wide_check(p, q, counts)
        else:
            raise AssertionError(line)
    assert reported_counts


def verify(lower, upper, native, *, offset=8192, wide_check=None):
    """Inclusive lower endpoint and exclusive upper endpoint."""
    parameters = []
    rows = []
    counts = Counter()
    small = prod(prime_list(200))
    for p in prime_list(upper - 1):
        if p < lower:
            continue
        counts['primes'] += 1
        m, sigma = M * p, S * (p + 1)
        if gcd(2 * m, sigma) != 10:
            continue
        counts['gcd10'] += 1
        deficit = 2 * m - sigma
        threshold = (sigma + isqrt(2 * m * sigma)) // deficit + 1
        bound = max(p + 1, threshold + offset)
        a, b = m // 5, sigma // 10
        modulus = 8 * b
        residue = -pow(a, -1, modulus) % modulus
        quotient, remainder = divmod(a * residue + 1, b)
        assert remainder == 0
        low_q = max(p + 1, sigma // deficit + 1)
        parameters.append(f'{p} {low_q} {bound} {residue} {quotient}')

        # Reuse the published triple-product sieve on the complementary interval.
        denominator = 2 * m * bound**2 - sigma * (bound + 1)**2
        assert denominator > 0
        low = bound**3
        high = bound**2 * (sigma * (bound + 1)**2 - 10) // denominator
        for product in range(low + (residue - low) % modulus, high + 1, modulus):
            counts['far_products'] += 1
            if gcd(small, product) == 1:
                rows.append((p, bound, product))
    check_narrow(native, parameters, counts, wide_check)
    far_products(rows, counts)
    return counts


def check_size_bound():
    cutoff = 2300000
    augmented_deficit = 2 * M - S + 10
    assert S < augmented_deficit * cutoff < 4 * S
    numerator = 27 * M * cutoff**4 * S**3
    denominator = (augmented_deficit * cutoff - S)**3
    assert numerator // denominator == 50026554991922501584517929859551194888094


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('lower', nargs='?', type=int, default=2300000)
    parser.add_argument('upper', nargs='?', type=int, default=2800000)
    parser.add_argument('--native', type=Path, default=Path(__file__).with_name('check_distinct_narrow'))
    args = parser.parse_args()
    assert 2300000 <= args.lower < args.upper <= 2800000
    check_size_bound()
    total = Counter()
    for start in range(args.lower, args.upper, 50000):
        stop = min(args.upper, start + 50000)
        counts = verify(start, stop, args.native)
        total.update(counts)
        print(start, stop, dict(counts), flush=True)
    print('Total', dict(total))
