"""Decide all powers of a fresh prime for a residue class of proper-divisor sums."""
from collections import deque
from functools import cache
from math import gcd, isqrt


def divisors(n):
    return sorted({factor for i in range(1, isqrt(n) + 1) if n % i == 0
                   for factor in (i, n // i)})


def sums(coins):
    mask = 1
    for coin in coins:
        mask |= mask << coin
    return mask


def indices(mask):
    while mask:
        one = mask & -mask
        yield one.bit_length() - 1
        mask ^= one


def audit(h, p, modulus=12, residue=6):
    assert p > 1 and divisors(p) == [1, p] and gcd(h, p) == 1
    ds = divisors(h)
    top = sums(ds[:-1])
    proper_total = sum(ds[:-1])
    total = proper_total + h
    assert total >= p - 1 and gcd(p, modulus) == 1
    # A bottom layer is the full divisor set of h, including h itself.
    actual_digits = top | (top << h)
    full_digits = (1 << (total + 1)) - 1
    full_top = (1 << (proper_total + 1)) - 1
    cap = total // (p - 1)
    place_mod = [sum(1 << x for x in range(r, proper_total + cap + 1, modulus))
                 for r in range(modulus)]

    def transitions(digit_mask):
        single = []
        for carry in range(cap + 1):
            row = [0] * p
            for d in indices(digit_mask):
                new, r = divmod(d + carry, p)
                assert new <= cap
                row[r] |= 1 << new
            single.append(row)

        @cache
        def from_mask(mask):
            result = [0] * p
            for c in indices(mask):
                result = [a | b for a, b in zip(result, single[c])]
            return result

        return from_mask

    def finish(mask, top_digits):
        possible = 0
        for c in indices(mask):
            possible |= top_digits << c
        return possible

    actual_next, full_next = transitions(actual_digits), transitions(full_digits)
    start = (1, 1, 0, 1)
    work = deque([(start, 0, 1)])
    visited = {start}
    while work:
        (actual, full, low_mod, multiplier), low, power = work.popleft()
        missing = finish(full, full_top) & ~finish(actual, top)
        target = (residue - low_mod) * pow(multiplier, -1, modulus) % modulus
        matches = missing & place_mod[target]
        if matches:
            x = next(indices(matches))
            return {"states_seen": len(visited), "prime_power": power, "hole": low + power * x}
        arow, frow = actual_next(actual), full_next(full)
        new_multiplier = multiplier * p % modulus
        for digit, (a, f) in enumerate(zip(arow, frow)):
            new = (a, f, (low_mod + multiplier * digit) % modulus, new_multiplier)
            if new not in visited:
                visited.add(new)
                work.append((new, low + power * digit, power * p))
    return {"states_seen": len(visited), "all_exponents_covered": True}


if __name__ == "__main__":
    for core, prime in [(15, 7), (105, 11), (105, 13), (1155, 1151),
                        (1155, 1153), (1155, 1163)]:
        print(core, prime, audit(core, prime), flush=True)
