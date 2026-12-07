"""Exact reciprocal-excess generation for the R371 D18 precursor."""
from collections import Counter
from functools import cache
from math import gcd, isqrt
import json


def primes_up_to(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


PRIMES = primes_up_to(100000)


@cache
def power_bound(lower, bit_count):
    # log_lower(m) < log_lower(2**bit_count). Using the latter gives an upper bound.
    max_m = (1 << bit_count) - 1
    power = 1
    count = 0
    while power * lower <= max_m:
        power *= lower
        count += 1
    return count


def sigma_test(m, target, lower=107):
    """Returns an arithmetic rejection or equality. Lower is a prime-factor floor."""
    if m == 1:
        return 'hit' if target == 1 else 'unit'
    if target <= m:
        return 'target below index one'
    proper_sum = target - m
    if proper_sum == 1:
        if m < lower:
            return 'below prime floor'
        # Occurs only for a proposed final prime. Use integer trial division throughout.
        if isqrt(m) > PRIMES[-1]:
            return 'requires large primality proof'
        return 'hit' if all(m % p for p in PRIMES if p*p <= m) else 'composite'
    if (proper_sum - 1)**2 < m:
        return 'proper sum below composite floor'
    omega = power_bound(lower, m.bit_length())
    limit = min(isqrt(m), (omega*target - 1) // proper_sum)
    if limit > PRIMES[-1]:
        return 'requires larger exact division'
    for p in PRIMES:
        if p < lower:
            continue
        if p > limit:
            break
        if m % p:
            continue
        residual = m
        block_sum = 1
        while residual % p == 0:
            residual //= p
            block_sum = p * block_sum + 1
        if target % block_sum:
            return 'block does not divide output'
        return sigma_test(residual, target // block_sum, p + 1)
    return 'least prime bound'


def test(e, delta):
    u = 13**e
    n, rem = divmod(delta*(13*u - 1) + 117, 105)
    target, rem2 = divmod(delta*u + 9, 8)
    assert rem == rem2 == 0
    if gcd(delta, 1365) != 1:
        return 'delta has forbidden prime'
    if gcd(n, 1365) != 1:
        return 'cofactor shares seed prime'
    for p in PRIMES:
        if p >= 107:
            break
        if n % p == 0:
            return 'cofactor below prime floor'
    return sigma_test(n, target)


def run(name, caps):
    counts = Counter()
    exceptions = []
    by_height = []
    for e, cap in caps:
        first = 223 if e % 4 == 2 else 279
        number = 0
        for delta in range(first, cap + 1, 280):
            verdict = test(e, delta)
            counts[verdict] += 1
            number += 1
            if verdict.startswith('requires') or verdict == 'hit':
                exceptions.append([e, delta, verdict])
        if number:
            by_height.append([e, number])
    return dict(name=name, counts=dict(counts), by_height=by_height, exceptions=exceptions)


def main():
    height_limit = 120
    core_limit = 10**18
    heights = [e for e in range(4, height_limit + 1) if e % 6 in (0, 4)]
    heights_bound = []
    for e in heights:
        u = 13**e
        if u*u > core_limit:
            break
        heights_bound.append((e, (core_limit//u - 117)//(13*u - 1)))
    outputs = [run('all A <= 10^18', heights_bound),
               run('4 <= e <= 120 and delta <= 100000', [(e, 100000) for e in heights])]
    # Exact sigma unit controls. The m values meet the supplied prime floor.
    for factors in [[(107, 1)], [(127, 2)], [(127, 1), (149, 3)], [(3, 3), (7, 2)]]:
        m = target = 1
        for p, f in factors:
            m *= p**f
            target *= (p**(f+1) - 1)//(p - 1)
        assert sigma_test(m, target, min(p for p, f in factors)) == 'hit'
    print(json.dumps(outputs, indent=2))


if __name__ == '__main__':
    main()
