"""Reproduce the 1155 certificates by unions of intervals of integer subset sums."""
from heapq import merge
from math import gcd, isqrt, prod


def primes(low, high):
    for n in range(max(2, low), high + 1):
        if all(n % i for i in range(2, isqrt(n) + 1)):
            yield n


def proper_ranges(prime_factors):
    ds = [1]
    for prime in prime_factors:
        ds += [prime * d for d in ds]
    assert len(set(ds)) == len(ds)
    runs = [(0, 0)]
    for coin in sorted(ds)[:-1]:
        new = []
        for x, y in merge(runs, ((a + coin, b + coin) for a, b in runs)):
            if new and x <= new[-1][1] + 1:
                new[-1] = (new[-1][0], max(y, new[-1][1]))
            else:
                new.append((x, y))
        runs = new
    assert runs[0][0] == 0 and runs[-1][1] == sum(ds) - max(ds)
    return runs


def missing(runs):
    return [(b + 1, c - 1) for (_, b), (c, _) in zip(runs, runs[1:])]


def sixes(gaps):
    for low, high in gaps:
        yield from range(low + (6 - low) % 12, high + 1, 12)


def main():
    seed = [3, 5, 7, 11]
    count = 0
    for p in primes(13, 1151):
        assert not list(sixes(missing(proper_ranges(seed + [p]))))
        count += 1
    print("single prime through 1151", count)
    for p, q, width, holes in [(1153, 1171, 1153, []), (1153, 2297, 1153, []),
                               (1163, 1181, 3492, []), (1153, 1163, 2311, [2310])]:
        runs = proper_ranges(seed + [p, q])
        s = runs[-1][1]
        central = next((lo, hi) for lo, hi in runs if lo <= s // 2 <= hi)
        assert central == (width, s - width)
        assert list(sixes(missing(runs))) == holes
        print(p, q, "total", s, "center", central, "holes in residue 6", holes)

    ranks = list(primes(2311, 2460))[:6]
    assert 384 * prod(ranks) < 385 * prod(p - 1 for p in ranks)
    second = list(primes(631, 700))[:6]
    assert 104 * prod(second) < 105 * prod(p - 1 for p in second)
    print("six saturated primes insufficient on both kernels", ranks, second)


if __name__ == "__main__":
    main()
