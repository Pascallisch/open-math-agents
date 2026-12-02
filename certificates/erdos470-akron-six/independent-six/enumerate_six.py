"""Independent ordered prime and exact exponent traversal for finite low-multiplicity slices."""

import argparse
import itertools
from collections import Counter
from functools import lru_cache
from math import isqrt, prod
from pathlib import Path

LIMIT = 2_000_000
SIEVE = bytearray([1]) * (LIMIT + 1)
SIEVE[:2] = bytes(2)
for _p in range(2, isqrt(LIMIT) + 1):
    if SIEVE[_p]:
        SIEVE[_p * _p :: _p] = bytes((LIMIT - _p * _p) // _p + 1)
PRIMES = [p for p, v in enumerate(SIEVE) if v]


@lru_cache(maxsize=131072)
def prime(n):
    if n <= LIMIT:
        return n >= 2 and bool(SIEVE[n])
    for q in PRIMES:
        if q * q > n:
            return True
        if n % q == 0:
            return False
    return all(n % q for q in range(PRIMES[-1] + 2, isqrt(n) + 1, 2))


@lru_cache(maxsize=131072)
def block(p, a):
    if a == 0:
        return 1
    if a == 1:
        return p + 1
    return (p ** (a + 1) - 1) // (p - 1)


def endpoints(m, s, pairs, a):
    assert s < 2 * m
    if a == 1:
        low = pairs[-1][0] + 2
        for p, e in pairs:
            t = s // block(p, e) * block(p, e - 1)
            low = max(low, t // (2 * (m // p) - t) + 1)
        high = (s - 1) // (2 * m - s)
        return (low, high) if low <= high else None
    upper = (2 * m - 1) // (2 * m - s)
    minimum = pairs[-1][0] + 2
    if minimum > upper:
        return None

    def abundant(q):
        return s * block(q, a) > 2 * m * q**a

    def primitive(q):
        if a > 1 and s * block(q, a - 1) >= 2 * m * q ** (a - 1):
            return False
        qpower = q**a
        qs = block(q, a)
        return all(
            s // block(p, e) * block(p, e - 1) * qs < 2 * (m // p) * qpower
            for p, e in pairs
        )

    if not abundant(minimum) or not primitive(upper):
        return None
    lo, hi = minimum, upper
    while lo < hi:
        mid = (lo + hi) // 2
        if primitive(mid):
            hi = mid
        else:
            lo = mid + 1
    lower = lo
    if not abundant(lower):
        return None
    lo, hi = lower, upper
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if abundant(mid):
            lo = mid
        else:
            hi = mid - 1
    return lower, lo


def trim(lo, hi):
    lo |= 1
    if not hi % 2:
        hi -= 1
    while lo <= hi and not prime(lo):
        lo += 2
    while hi >= lo and not prime(hi):
        hi -= 2
    return (lo, hi) if lo <= hi else None


def profiles(k, maxweight):
    for e in itertools.product(range(1, maxweight - k + 2), repeat=k):
        if sum(e) <= maxweight:
            yield e


def discover(es):
    def rec(ps, m, s):
        i = len(ps)
        rest = es[i:]
        if len(rest) == 1:
            ends = endpoints(m, s, list(zip(ps, es)), rest[0])
            if ends and (span := trim(*ends)):
                yield (ps, span)
            return
        p = ps[-1] + 2 if ps else 3
        while s * prod(block(p, a) for a in rest) > 2 * m * p ** sum(rest):
            if prime(p):
                t, u = m * p ** es[i], s * block(p, es[i])
                if u < 2 * t:
                    yield from rec((*ps, p), t, u)
            p += 2

    yield from rec((), 1, 1)


def render(out, primes, exponents, span):
    lo, hi = span
    print(" ".join(f"{p}^e{i}" for i, p in enumerate(primes)) + " q^e5", file=out)
    print(f"q: {lo} -> {hi}", file=out)
    print("With {e0, e1, e2, e3, e4, e5, }", file=out)
    print("     {" + ", ".join(map(str, exponents)) + ", }", file=out)


def direct(primes, exponents):
    n = prod(p**e for p, e in zip(primes, exponents))
    divisors = [1]
    for p, e in zip(primes, exponents):
        divisors = [d * p**a for d in divisors for a in range(e + 1)]
    return sum(divisors) > 2 * n and all(
        sum(d for d in divisors if n // p % d == 0) < 2 * (n // p) for p in primes
    )


def self_test():
    assert [len(list(profiles(6, k))) for k in (6, 8, 10, 12)] == [1, 28, 210, 924]
    assert trim(14, 16) is None and trim(14, 20) == (17, 19)
    e = (2, 1, 1, 1, 1, 1)
    ps = (3, 5, 7, 107, 3761)
    m = prod(p**a for p, a in zip(ps, e))
    s = prod(block(p, a) for p, a in zip(ps, e))
    assert trim(*endpoints(m, s, list(zip(ps, e)), 1)) == (3767, 828523)
    assert direct((*ps, 3767), e)
    e = (1, 1, 1, 1, 1, 2)
    for ps, interval in discover(e):
        m = prod(p**a for p, a in zip(ps, e))
        s = prod(block(p, a) for p, a in zip(ps, e))
        lo, hi = interval
        assert trim(*endpoints(m, s, list(zip(ps, e)), 2)) == interval
        assert direct((*ps, lo), e) and direct((*ps, hi), e)
        q = hi + 2
        while not prime(q):
            q += 2
        assert not direct((*ps, q), e)
        break
    else:
        raise AssertionError("Expected a square of the final prime.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weight", type=int, default=12)
    parser.add_argument("--checker-input", type=Path)
    parser.add_argument("--ledger", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("All unit cases passed.")
    if args.checker_input is None and args.ledger is None and args.self_test:
        return
    if args.checker_input is None or args.ledger is None or args.weight < 6:
        parser.error("Provide --checker-input, --ledger, and a weight of at least 6.")
    counts = Counter()
    max_p = max_q = 0
    with args.checker_input.open("w") as checker, args.ledger.open("w") as ledger:
        for e in profiles(6, args.weight):
            for ps, span in discover(e):
                render(checker, ps, e, span)
                print(*ps, *e, *span, sep="\t", file=ledger)
                counts[sum(e)] += 1
                max_p = max(max_p, ps[-1])
                max_q = max(max_q, span[-1])
    for weight, n in sorted(counts.items()):
        print(f"Multiplicity {weight}: {n} prime intervals")
    print("Total prime intervals", sum(counts.values()))
    print("Largest fifth and sixth primes", max_p, max_q)


if __name__ == "__main__":
    main()
