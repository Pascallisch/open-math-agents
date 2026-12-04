"""Find all N=q³h with q³≥h, q∤h and 1≤σ(N)−2N≤250 up to a prime endpoint."""

import argparse
import json
from math import gcd, isqrt, prod
from pathlib import Path

from sympy import factorint


def odd_primes_through(limit):
    root = isqrt(limit)
    sieve = bytearray(b'\x01') * (root + 1)
    sieve[:2] = b'\0\0'
    for divisor in range(2, isqrt(root) + 1):
        if sieve[divisor]:
            multiples = range(divisor**2, root + 1, divisor)
            sieve[divisor**2::divisor] = b'\0' * len(multiples)
    small_primes = [p for p in range(2, root + 1) if sieve[p]]

    for low in range(3, limit + 1, 500_000):
        high = min(low + 500_000, limit + 1)
        segment = bytearray(b'\x01') * (high - low)
        for p in small_primes:
            if p*p >= high:
                break
            first = max(p*p, ((low + p - 1)//p)*p)
            segment[first - low::p] = b'\0' * len(range(first, high, p))
        for offset, prime in enumerate(segment):
            if prime:
                yield low + offset


def sigma(n, exponent_multiplier=1):
    return int(prod((p**(exponent_multiplier*e + 1) - 1)//(p - 1)
                    for p, e in factorint(n).items()))


def search(limit):
    prime_count = small_cofactors = 0
    curve_points, hits = [], []
    for q in odd_primes_through(limit):
        prime_count += 1
        cube = q**3
        block_sum = 1 + q + q*q + cube
        for excess in range(2*q + 2, 251, 2):
            largest_k = (2*cube + excess*q)//block_sum
            for k in range(1, largest_k + 1):
                twice_h = k*block_sum - excess*q
                if twice_h <= 0 or twice_h % 2:
                    continue
                h = twice_h//2
                if h % 2 == 0 or gcd(h, q) != 1:
                    continue
                small_cofactors += 1
                if sigma(h)*block_sum == 2*h*cube + excess:
                    hits.append(dict(p=q, h=h, E=excess, K=k))

        lowest_h = (block_sum - min(250, 2*q)*q)//2
        highest_h = (block_sum - 2*q)//2
        for y in range(isqrt(max(lowest_h - 1, 0)) + 1, isqrt(highest_h) + 1):
            if y % 2 == 0 or y % q == 0 or y*y > cube:
                continue
            excess, rem = divmod(block_sum - 2*y*y, q)
            if rem or not 0 < excess <= min(250, 2*q):
                continue
            sigma_h = sigma(y, exponent_multiplier=2)
            curve_points.append([q, excess, y, sigma_h])
            if sigma_h == cube - excess*(q - 1):
                hits.append(dict(p=q, h=y*y, E=excess, K=1))

    return dict(inclusive_prime_endpoint=limit, odd_primes=prime_count,
                small_cofactors=small_cofactors, integral_curve_points=curve_points,
                full_equation=hits)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('end', type=int)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not 3 <= args.end <= 1_000_000_000:
        parser.error('the inclusive prime endpoint must be between 3 and 1000000000')
    result = search(args.end)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(args.end, result['odd_primes'], result['small_cofactors'],
          result['integral_curve_points'], result['full_equation'])
