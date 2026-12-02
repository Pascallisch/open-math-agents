"""Exclude large solutions of the four-prime equation using prime factorization."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

from flint import fmpz

A = 21_685_120
B = 21_686_049
M = 3 * B


def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def prime_interval(lower, upper, base_primes):
    first = lower | 1
    if first > upper:
        return []
    flags = bytearray([1]) * ((upper-first)//2 + 1)
    for p in base_primes:
        if p == 2:
            continue
        if p*p > upper:
            break
        v = max(p*p, -(-first//p)*p)
        if v % 2 == 0:
            v += p
        if v <= upper:
            j = (v-first)//2
            flags[j::p] = bytes((len(flags)-1-j)//p + 1)
    return [first+2*j for j, flag in enumerate(flags) if flag]


def q_bounds(p):
    h, c = A*(p+1), B*p
    lower = max(p, h//(c-h)) + 1
    lo, hi = 1, lower
    while h*(hi+1)**3 > c*hi**3:
        hi *= 2
    while lo < hi:
        mid = (lo+hi+1)//2
        if h*(mid+1)**3 > c*mid**3:
            lo = mid
        else:
            hi = mid-1
    assert h*(lo+1)**3 > c*lo**3 and h*(lo+2)**3 <= c*(lo+1)**3
    return lower, lo


def contribute_windows(p, threshold):
    h, gap = A*(p+1), B*p - A*(p+1)
    lower, limit = q_bounds(p)
    width = 1
    while lower <= limit:
        upper = min(lower+width-1, limit)
        z = Fraction(h*(lower+1), gap*lower-h)
        big_b = h*(upper+1)
        bound = M*p*upper*(2*z+1)*(z+big_b*(z+1))
        if bound >= threshold:
            yield lower, upper
        lower = upper+1
        width *= 2


def tails(a, b, q, base, threshold, counts):
    """Recover every ordered odd root pair (r,s) with base*r*s >= threshold."""
    d = a-b
    assert d > 0
    if gcd(b, d) != 1:
        return
    target = a*b-d
    lower = max(1, d*(q+1)-b)
    # x=dr-b with r odd; x + target/x decreases for x below sqrt(target).
    first = lower + (d-b-lower) % (2*d)
    if first*first >= target:
        return
    if base*(b+first)*(b*first+target) < threshold*d*d*first:
        return
    factors = fmpz(target).factor()
    assert all(prime.is_prime() and exponent > 0 for prime, exponent in factors)
    assert prod(int(prime)**exponent for prime, exponent in factors) == target
    divisors = [1]
    for prime, exponent in factors:
        divisors = [u*int(prime)**j for u in divisors for j in range(exponent+1)]
    counts["factorizations"] += 1
    counts["divisors"] += len(divisors)
    for x in divisors:
        if x*x >= target or (x+b) % d or (target//x+b) % d:
            continue
        r, s = (x+b)//d, (target//x+b)//d
        if q < r < s and r % 2 and s % 2 and base*r*s >= threshold:
            assert a*r*s + 1 == b*(r+1)*(s+1)
            yield r, s


def run(exponent):
    threshold = 10**exponent
    p_primes = primes_through(100_000)
    small_primes = primes_through(80_000)
    assert A//(B-A) == 23_342
    assert not any(23_342 < p < 23_371 and gcd(p+1,B)==1 for p in p_primes)
    assert A*(100_000+1)**4 < B*100_000**4
    assert list(tails(85, 62, 3, 1, 35, Counter())) == [(5, 7)]
    assert list(tails(85, 62, 3, 1, 36, Counter())) == []
    counts = Counter()
    for p in p_primes:
        if p < 23_371 or gcd(p+1, B) != 1:
            continue
        for lo, hi in contribute_windows(p, threshold):
            counts["intervals"] += 1
            counts["integers"] += hi-lo+1
            assert isqrt(hi) < 80_000
            for lower in range(lo, hi+1, 100_000):
                upper = min(hi, lower+99_999)
                for q in prime_interval(lower, upper, small_primes):
                    if gcd(q+1, B) != 1:
                        continue
                    counts["pairs"] += 1
                    for r, s in tails(B*p*q, A*(p+1)*(q+1), q, M*p*q, threshold, counts):
                        raise AssertionError(("ordered integer roots",p,q,r,s))
    print("Threshold", threshold, "counts", dict(counts), "ordered odd completions", 0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("exponent", type=int)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run(args.exponent)
