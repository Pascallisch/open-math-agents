"""Recount Duet's finite prime-power tests using sorted intervals and factored inputs."""
from collections import Counter
from heapq import merge
from math import isqrt


def divisors(n):
    return sorted({v for d in range(1, isqrt(n) + 1) if n % d == 0 for v in (d, n // d)})


def first_gap(coins, g):
    total = sum(coins)
    intervals = [(0, 0)]
    for coin in coins:
        new = []
        for a, b in merge(intervals, ((x + coin, y + coin) for x, y in intervals)):
            if not new or a > new[-1][1] + 1:
                new.append((a, b))
            else:
                new[-1] = (new[-1][0], max(new[-1][1], b))
        intervals = new
    for (_, b), (a, _) in zip(intervals, intervals[1:]):
        low = max(b + 1, g)
        if low <= min(a - 1, total - g):
            return low
    return None


def main():
    primes = [n for n in range(3, 6051, 2) if len(divisors(n)) == 2]
    counts = Counter()
    failures = []
    for h in range(1, 6001, 2):
        ds = divisors(h)
        s = sum(ds[:-1])
        if s >= h or s < 3:
            continue
        bits = 1
        for d in ds[:-1]:
            bits |= bits << d
        # Complement symmetry about s/2 turns the highest low hole into the minimal cutoff.
        lower_holes = ~bits & ((1 << (s // 2 + 1)) - 1)
        smallest_g = lower_holes.bit_length()
        for g in range(smallest_g, smallest_g + 3):
            if s < 2 * g + 1:
                continue
            for p in primes:
                if p > s - 2 * g + 41:
                    break
                if h % p == 0:
                    continue
                slack = (s - 2 * g + 1 - p, p + s - 2 * g + 1 - h,
                         h + s - 2 * g + 1 - (g - 1) * p)
                bad = [i + 1 for i, value in enumerate(slack) if value < 0]
                if len(bad) > 1 or min(slack) < -40:
                    continue
                category = bad[0] if bad else 0
                power = p
                ds_n = list(ds)
                while h * power <= 20_000_000:
                    ds_n.extend(power * d for d in ds)
                    coins = sorted(ds_n)[:-1]
                    miss = first_gap(coins, g)
                    counts[category] += 1
                    if miss is not None:
                        failures.append((category, h, p, power, g, miss))
                    power *= p
    print("test counts", sorted(counts.items()), "failures", sorted(failures))
    assert counts == {0: 2073, 1: 4, 2: 427, 3: 28}
    assert Counter(x[0] for x in failures) == {1: 2, 2: 1}


if __name__ == "__main__":
    main()
