"""Reconstruct the digit check with a segmented sieve and boxes of 32 consecutive counts."""
from array import array
from bisect import bisect_right
from fractions import Fraction
from math import isqrt

TARGET = 75_000_000_000
UNIT = 10**12


def primes_to(n):
    root = isqrt(n)
    tiny = []
    for x in range(2, root + 1):
        if all(x % p for p in tiny if p * p <= x):
            tiny.append(x)
    values = array("I")
    for low in range(2, n + 1, 32768):
        high = min(n + 1, low + 32768)
        marks = bytearray([1]) * (high - low)
        for p in tiny:
            if p * p >= high:
                break
            first = max(p*p, ((low + p - 1) // p) * p)
            if first < high:
                marks[first - low::p] = bytes(1 + (high - 1 - first) // p)
        values.extend(i for i in range(low, high) if marks[i - low])
    return values


def reciprocal(primes, start, count):
    a = array("Q", [0])
    offset = bisect_right(primes, start)
    for p in primes[offset:offset + count]:
        a.append(a[-1] + UNIT // (p-1) + 1)
    assert len(a) == count + 1
    return a


def capacities(primes):
    counts = [0, 1]  # at most one length through 50
    levels = [0, 3]
    pool = set()
    occupied = set()
    for p in primes[bisect_right(primes, 50):]:
        cover = counts[-1] + 1
        for d in (2, 3):
            v = 1 + (p - 1) // d
            if d*(v-1) == p-1 and v in pool and v not in occupied:
                assert p not in occupied
                occupied.add(v)
                occupied.add(p)
                cover -= 1
                break
        pool.add(p)
        counts.append(cover)
        levels.append(p)
        assert cover == 1 + len(pool) - len(occupied)//2
        if cover >= 40_000:
            break
    degree = [0]*40001
    for c, p in zip(counts, levels):
        if c and not degree[c]:
            degree[c] = p
    assert all(degree[1:]) and 5*39999*(degree[39999]-1) > TARGET
    return degree


def check():
    ps = primes_to(6_000_000)
    degrees = capacities(ps)
    normal = reciprocal(ps, 100000, 40000)
    exotic = reciprocal(ps, 1000000, isqrt(TARGET))
    worst = (0, 0, 0, 0)
    for first in range(0, 40000, 32):
        last = first + 31
        k = isqrt(TARGET)
        if first:
            den = 5 * (degrees[first] - 1)
            if den * first > TARGET:
                break
            # Every admissible R in this box obeys this K bound.
            k = min(k, (TARGET - den * first) // (3*den))
        worst = max(worst, (normal[last] + exotic[k], first, last, k))
    share = Fraction(worst[0], UNIT)
    assert share < Fraction(1348, 10000)
    exponent = Fraction(1348, 10000) + Fraction(1,1023) + Fraction(320000,319999**2)
    # Sum explicitly to order 6, then bound the Taylor tail from order 7.
    term = total = Fraction(1)
    for i in range(1, 7):
        term = term * exponent / i
        total += term
    total += term * exponent / (7 * (1 - exponent / 8))
    cap = Fraction(11,10)*Fraction(4,3)*Fraction(8,7)*Fraction(31,30)*Fraction(127,126)*total
    assert cap < 2
    print("largest box upper numerator and [Rlo,Rhi], K upper", worst)
    print("denominator", UNIT, "index using 0.1348 <", float(cap))
    print("uniform decimal digit threshold", TARGET + 1)


if __name__ == "__main__":
    check()
