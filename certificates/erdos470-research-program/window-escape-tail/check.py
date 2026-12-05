"""Independent exact endpoint checks for the escape theorem, Python stdlib."""
from itertools import combinations
from math import gcd, isqrt, prod

def subset_intervals(coins):
    intervals = [(0, 0)]
    for coin in coins:
        translated = [(left + coin, right + coin) for left, right in intervals]
        merged = []
        for left, right in sorted(intervals + translated):
            if merged and left <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
            else:
                merged.append((left, right))
        intervals = merged
    return intervals

def balanced_product(values):
    if len(values) <= 64:
        return prod(values)
    midpoint = len(values) // 2
    return balanced_product(values[:midpoint]) * balanced_product(values[midpoint:])

def primes_between(start, end):
    sieve = bytearray([1]) * (end + 1)
    sieve[:2] = bytes(2)
    for divisor in range(2, isqrt(end) + 1):
        if sieve[divisor]:
            entries = range(divisor * divisor, end + 1, divisor)
            sieve[entries.start::divisor] = bytes(len(entries))
    return [p for p in range(start, end + 1) if sieve[p]]

factors = [3, 5, 7, 89, 97]
core = prod(factors)
divisors = sorted(prod(choice) for i in range(len(factors) + 1)
                  for choice in combinations(factors, i))
total = sum(divisors)
proper_sum = total - core
intervals = subset_intervals(divisors[:-1])
assert intervals[0][0] == 0 and intervals[-1][1] == proper_sum
holes = {v for (_, right), (left, _) in zip(intervals, intervals[1:])
         for v in range(right + 1, left)}
fringe = {2, 14, 17, 70, 73, 85, 88, 91}
assert holes == fringe | {proper_sum - x for x in fringe}
assert (core, proper_sum, gcd(2 * core, total)) == (906465, 786975, 210)
assert 4 * proper_sum >= core + 183
assert 2 * (core - proper_sum) + 183 < core
assert 210 * (core - 210 - 183) > 52 * 4 * core
print('Core', core, 'proper sum', proper_sum, 'low holes', sorted(fringe))
print('All-height escape-tail bound: at least 53 distinct fresh primes')
# The maximum possible index for t distinct fresh primes is approached
# at the t smallest eligible primes, each at unbounded exponent.
primes = primes_between((proper_sum - 183) // 2 + 1, 977269)
assert (primes[0], len(primes), primes[-1]) == (393401, 43533, 977269)
pre = primes[:-1]
numerator = total * balanced_product(pre)
denominator = 2 * core * balanced_product([p - 1 for p in pre])
assert numerator < denominator
assert numerator * primes[-1] > denominator * (primes[-1] - 1)
print('Immediate escape: first prime', primes[0], 'minimum count', len(primes),
      'last prime at saturation crossing', primes[-1])
