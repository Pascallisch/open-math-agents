#!/usr/bin/env python3
"""Check the individual certificates and compare small values with a direct sieve."""
import argparse
from array import array
import json
from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def number_of_prime_factors(n):
    count = 0
    for p in range(3, isqrt(n) + 1, 2):
        if n % p == 0:
            count += 1
            while n % p == 0:
                n //= p
    return count + int(n != 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('records')
    parser.add_argument('--limit', type=int, default=2_000_000)
    parser.add_argument('--k', type=int, default=4)
    args = parser.parse_args()
    certified = set()
    greedy_failures = 0
    for line in open(args.records):
        row = json.loads(line)
        n, primes, exps = row['n'], row['primes'], row['exponents']
        assert len(primes) == len(exps) and 1 <= len(primes) <= args.k
        assert primes == sorted(set(primes)) and all(p > 2 and is_prime(p) for p in primes)
        assert all(e >= 1 for e in exps) and n == prod(p**e for p, e in zip(primes, exps))
        series = [sum(p**a for a in range(e + 1)) for p, e in zip(primes, exps)]
        sigma = prod(series)
        assert 0 < row['excess'] == sigma - 2*n
        for i, (p, e) in enumerate(zip(primes, exps)):
            assert sigma // series[i] * (series[i] - p**e) < 2 * (n//p)
        selected = row['excess_witness']
        assert len(selected) == len(set(selected)) and sum(selected) == row['excess']
        assert all(0 < d < n and n % d == 0 for d in selected)
        divisors = [1]
        for p, e in zip(primes, exps):
            divisors = [d * p**a for d in divisors for a in range(e + 1)]
        remainder = row['excess']
        for d in sorted(divisors, reverse=True):
            if d != n and d <= remainder:
                remainder -= d
        greedy_failures += int(remainder != 0)
        assert n not in certified
        certified.add(n)

    bound = args.limit
    sigma = array('I', [0]) * (bound+1)
    for d in range(1, bound+1, 2):
        for multiple in range(d, bound+1, 2*d):
            sigma[multiple] += d
    has_nondeficient_divisor = bytearray(bound+1)
    reference = set()
    for n in range(3, bound+1, 2):
        if sigma[n] < 2*n or has_nondeficient_divisor[n]:
            continue
        if sigma[n] > 2*n and number_of_prime_factors(n) <= args.k:
            reference.add(n)
        for multiple in range(3*n, bound+1, 2*n):
            has_nondeficient_divisor[multiple] = True
    assert reference == {n for n in certified if n <= bound}
    print(f'Checked the factorizations, primitivity inequalities and excess witnesses for {len(certified)} rows.')
    print(f'Descending greedy subtraction fails for {greedy_failures} of the certified numbers.')
    print(f'Direct odd divisor sieve through {bound:,} independently agrees on {len(reference)} primitive abundant values with at most {args.k} distinct primes.')


if __name__ == '__main__':
    main()
