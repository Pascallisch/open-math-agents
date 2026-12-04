"""Exact controls on the two Eulerian cofactor equations and E=30 rank."""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % k for k in range(2,isqrt(n)+1))


def factors(n):
    result = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


def represented(divisors, target):
    bits = 1
    for q in divisors:
        bits |= bits << q
    return bool(bits & (1 << target))


def small_weirdness(E):
    checked = 0
    ps = [p for p in range(5,E+1) if prime(p)]
    for count in range(len(ps)+1):
        for group in combinations(ps,count):
            primes = set(group)
            if E == 18 and 5 in primes:
                continue
            for e3 in (2,4):
                if E == 30 and e3 == 2 and 13 in primes:
                    continue
                n = 3**e3 * prod(p*p for p in primes)
                ds = [d for d in range(1,E+1) if n % d == 0]
                if E == 18:
                    predicted = 17 in primes or {7,11} <= primes
                else:
                    predicted = e3 >= 4 or bool({5,7,17,29} & primes) or {11,19} <= primes
                assert represented(ds,E) == predicted
                checked += 1
    return checked


def index(p, e):
    return F((p**(e+1)-1)//(p-1),p**e)


def rank():
    eligible = [r for r in range(3,338) if prime(r) and r % 120 in (1,73,97)
                and all(p % 4 == 1 and p != 5 for p in factors((r+1)//2))
                and pow(r,6,13) == 1]
    assert eligible == [313,337]
    ordinary = [11,23,31,37,41,43,47,53,59,61]
    sat = lambda p: F(p,p-1)
    highest = F(13,9)*sat(313)*prod(sat(p) for p in ordinary)
    assert F(13,9)*sat(313) < 2-F(8,9*313)
    target = 2-F(8,9*313*11**2)
    variants = (highest*sat(67)/sat(61), highest*sat(19)/sat(11),
                highest*sat(337)/sat(313))
    assert max(variants) < target < 2 < highest
    assert pow(313,3,7) == 6
    for p in (11,23):
        assert (p*p+p+1) % 7 == 0
    minimum = F(13,9)*index(313,1)*prod(index(p,4 if p in (11,23) else 2) for p in ordinary)
    assert minimum > 2
    print("eligible Euler primes through 337",eligible)
    print("minimal rank-12 support saturation",highest)
    print("alternative support ceilings",*variants)
    print("elementary target floor",target)
    print("rank-12 forced-exponent lower index",minimum)
    print("E=30 weird lower ranks for A and N",13,15)


if __name__ == "__main__":
    print("low-divisor pattern counts (E=18,30)",small_weirdness(18),small_weirdness(30))
    rank()
