"""All stationary supports obtained by deleting one prime from one consecutive run."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import accumulate
from math import prod
from pathlib import Path


spec = spec_from_file_location("palette_run",
                               Path(__file__).with_name("palette-run-one-free.py"))
base = module_from_spec(spec)
spec.loader.exec_module(base)


def candidates(inverse, window, length, log_x, log_error, max_tail):
    # z = sum f(p) - log(X/K) obeys 0 < z - f(h) < 2d*.
    low = window - log_x - log_error
    high = window + 7 * length - log_x
    return range(bisect_left(inverse, -high),
                 bisect_right(inverse, -low + max_tail + 7))


def plant(primes, weights, inverse, start, length, offset, max_tail):
    index = start + offset
    support = [*primes[start:index], *primes[index + 1:start + length]]
    x, k, count = base.plant_level(support)
    log_x, error = base.ratio_log(x, k)
    window = sum(weights[start:start + length])
    assert list(candidates(inverse, window, length, log_x, error, max_tail)) == [index]
    radical = prod(support)
    totient = prod(p - 1 for p in support)
    defect = 1 - Fraction(x * totient, k * radical)
    possibilities = base.cube_ranges(support, defect, set(support))
    assert 0 < defect < Fraction(base.MAX_RANK, base.V**3) and count in possibilities
    print("planted exact return", primes[start], primes[start + length - 1], length,
          "recovered removed prime", primes[index], "actual squared count", count,
          "permitted", possibilities)


def main():
    primes = base.primes_through(base.Y)
    n = len(primes)
    weights = [base.log_weight(p, 6) for p in primes]
    inverse = [-w for w in weights]
    assert all(a < b for a, b in zip(inverse, inverse[1:]))
    prefix = [0, *accumulate(weights)]
    log_x = base.log_weight(base.X, 10)
    max_tail = (2 * base.SCALE * base.MAX_RANK + base.V**3 - 1) // base.V**3
    first_n, last_n = base.MIN_RANK + 1, base.MAX_RANK + 1
    min_w = log_x + weights[-1] - 7 * last_n
    max_w = log_x + 11 + weights[0] + 7 + max_tail
    stats = Counter()
    cards = []
    for start in range(n - first_n + 1):
        first, stop = start + first_n, min(start + last_n, n) + 1
        left = bisect_left(prefix, prefix[start] + min_w, first, stop)
        right = bisect_right(prefix, prefix[start] + max_w, left, stop)
        for end in range(left, right):
            stats["window enclosures"] += 1
            window = prefix[end] - prefix[start]
            for index in candidates(inverse, window, end - start, log_x, 11, max_tail):
                stats["all log hits"] += 1
                record = (primes[start], primes[end - 1], end - start, primes[index])
                if not start <= index < end:
                    stats["outside full run"] += 1
                    cards.append((record, "outside"))
                    continue
                stats["inside full run"] += 1
                actual = [*primes[start:index], *primes[index + 1:end]]
                defect = 1 - Fraction(base.X * prod(p - 1 for p in actual),
                                      base.K * prod(actual))
                if not 0 < defect < Fraction(base.MAX_RANK, base.V**3):
                    scaled = (defect * base.V**3 * 10**9) // base.MAX_RANK
                    cards.append((record, "global defect fails; floor(1e9*D/dmax)", scaled))
                    continue
                stats["global defect passes"] += 1
                raw = base.cube_ranges(actual, defect, set(actual))
                if not raw:
                    cards.append((record, "all-prime count fails"))
                    continue
                eligible = {p for p in actual if base.eligible_cubic(p)}
                counts = base.cube_ranges(actual, defect, eligible)
                if counts:
                    stats["all-factor count passes"] += 1
                cards.append((record, "cube counts, raw and all-factor", raw, counts))
    print("full primes", n, "endpoints", primes[0], primes[-1])
    print("inclusive full run lengths", first_n, last_n, "consecutive runs",
          sum(n - j + 1 for j in range(first_n, last_n + 1)))
    print("run/member-removal placements before filters",
          sum((n - j + 1) * j for j in range(first_n, last_n + 1)))
    print("counters", sorted(stats.items()))
    for card in cards:
        print("card", *card)
    plant(primes, weights, inverse, 0, first_n, first_n // 2, max_tail)
    plant(primes, weights, inverse, n - last_n, last_n, last_n - 1, max_tail)


if __name__ == "__main__":
    main()
