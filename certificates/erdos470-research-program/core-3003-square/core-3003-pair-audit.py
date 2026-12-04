"""Independent proper-divisor interval and modulo-210 checks for the 3003² core."""

from heapq import merge
from itertools import product
from math import gcd, isqrt, prod


BASE = {3: 2, 7: 2, 11: 2, 13: 2}


def proper_divisors(factors):
    powers = [[p**i for i in range(e + 1)] for p, e in factors.items()]
    return sorted(prod(items) for items in product(*powers))[:-1]


def add_coin(intervals, coin):
    translated = ((lo + coin, hi + coin) for lo, hi in intervals)
    result = []
    for lo, hi in merge(intervals, translated):
        if result and lo <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(result[-1][1], hi))
        else:
            result.append((lo, hi))
    return result


def all_sums(coins):
    intervals = [(0, 0)]
    for coin in coins:
        intervals = add_coin(intervals, coin)
    return intervals


def six_hole_pattern(s):
    return [(0, 1), (3, 4), (7, s - 7), (s - 4, s - 3), (s - 1, s)]


def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def first_primes(start, stop, step, count):
    result = []
    for n in range(start, stop, step):
        if is_prime(n):
            result.append(n)
            if len(result) == count:
                break
    assert len(result) == count
    return result


def check_wheel(k0, w0):
    rows = []
    for residue in range(210):
        offsets = [a for a in range(1, 1891) if gcd(residue + a, 210) == 1][:408]
        assert len(offsets) == 408
        assert all(offsets[i] >= (i // 48) * 210 + (i % 48) * 3 for i in range(408))
        one_period = [a for a in range(1, 211) if gcd(residue + a, 210) == 1]
        repeated = [210 * j + a for j in range(9) for a in one_period]
        assert len(one_period) == 48 and repeated[:408] == offsets
        rows.append((sum(offsets), offsets[-1], offsets[0]))
    lower = sum((i // 48) * 210 + (i % 48) * 3 for i in range(408))
    assert lower == 350460
    minimum, maximum = min(row[0] for row in rows), max(row[0] for row in rows)
    minimizers = [i for i, row in enumerate(rows) if row[0] == minimum]
    maximizers = [i for i, row in enumerate(rows) if row[0] == maximum]
    print(f'210 residues, 408 positive offsets: hand sum {lower}; '
          f'exact minimum {minimum} at {minimizers}, maximum {maximum} at {maximizers}.')
    print(f'Largest 408th offset {max(row[1] for row in rows)}; '
          f'at K0 mod 210 = {k0 % 210}: (sum, last, first) = {rows[k0 % 210]}.')
    # Lower >= 819 and if <=408 primes lie above K, then d < 819 W/K < 2*819.
    assert k0 > w0 // 2
    # d=819 gives W=K+832. Multiply the claimed strict inequality by K(K+1890)(K+832).
    slope = lower - 819 * 832 // 2
    constant = 832 * lower - 1890 * (819 * 832 // 2)
    assert slope > 0 and slope * k0 + constant > 0
    print(f'Last strict comparison: {slope}K{constant:+d}; at K0 {slope*k0+constant}.')
    assert 819 * k0 > 818 * w0
    print(f'410 total at final stall: 819K0−818V = {819*k0-818*w0}.')
    assert 819 * k0 > 815 * w0
    print(f'204 in one dyadic interval: 819K0−815V = {819*k0-815*w0}.')


def check_pair(p, r):
    print(f'Pair p={p} r={r}')
    for e, f in [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2), (3, 4)]:
        factors = dict(BASE)
        factors.update({q: n for q, n in [(p, e), (r, f)] if n})
        ds = proper_divisors(factors)
        s = sum(ds)
        sums = all_sums(ds)
        missing = s + 1 - sum(hi - lo + 1 for lo, hi in sums)
        gap = max(right[0] - left[1] for left, right in zip(sums, sums[1:]))
        if e and f:
            assert sums == six_hole_pattern(s)
        else:
            assert missing > 6
            assert all(not (lo <= 7 and s - 7 <= hi) for lo, hi in sums)
        print(f'  ({e},{f}): divisors={len(ds)}, missing={missing}, max_gap={gap}')


def main():
    w0 = prod(p**e for p, e in BASE.items())
    ds = proper_divisors(BASE)
    s0 = sum(ds)
    gamma = gcd(w0, w0 + s0)
    k0 = s0 - 13
    assert (w0, s0, gamma, k0) == (9018009, 9017190, 819, 9017177)
    assert all_sums(ds) == six_hole_pattern(s0)

    # A separate non-interval bitset computation of all core sums.
    bits = 1
    for d in reversed(ds):
        bits |= bits << d
    excluded = ((1 << (s0 + 1)) - 1) ^ bits
    holes = []
    while excluded:
        lowest_bit = excluded & -excluded
        holes.append(lowest_bit.bit_length() - 1)
        excluded -= lowest_bit
    assert holes == [2, 5, 6, s0 - 6, s0 - 5, s0 - 2]
    print(f'V={w0}, s(V)={s0}, gcd(V,σ(V))={gamma}, K0={k0}; '
          f'{len(ds)} proper divisors; holes {holes}.')
    for p in BASE:
        higher = dict(BASE)
        higher[p] += 1
        excess = sum(proper_divisors(higher)) - p * w0
        assert 7 <= excess <= s0 - 7 and (bits >> excess) & 1
        print(f'Core multiplier {p}: excess {excess} represented.')
    check_wheel(k0, w0)
    cutoff = (w0 + k0) // 3
    low = first_primes(cutoff + 1, cutoff + 300, 1, 2)
    high = sorted(first_primes(k0, k0 - 300, -1, 2))
    print(f'First high prime strictly above K0: {first_primes(k0+1,k0+300,1,1)[0]}.')
    for p, r in [tuple(low), (low[0], high[1]), tuple(high)]:
        assert (w0 + k0) < 3 * p < 3 * r <= 3 * k0
        check_pair(p, r)


if __name__ == '__main__':
    main()
