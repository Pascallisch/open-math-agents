"""Independent direct divisor checks for the fixed powers and prime-row reserve results."""

from itertools import product
from math import isqrt, prod


FRINGE = {2, 7, 11, 22}
DOUBLE = {a + b for a, b in product(FRINGE, repeat=2)}


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in reversed(small) if d * d != n]


def sigma(n):
    return sum(divisors(n))


def prime(p):
    return p >= 2 and len(divisors(p)) == 2


def reachable(coins, limit=None):
    out = 1
    mask = (1 << (limit + 1)) - 1 if limit is not None else None
    for c in coins:
        if limit is not None and c > limit:
            continue
        out |= out << c
        if mask is not None:
            out &= mask
    return out


def bit_positions(mask):
    while mask:
        lowest = mask & -mask
        yield lowest.bit_length() - 1
        mask ^= lowest


def holes(coins):
    total = sum(coins)
    return list(bit_positions(((1 << (total + 1)) - 1) ^ reachable(coins)))


def first_center_hole(coins):
    total = sum(coins)
    absent = ~reachable(coins) & ((1 << (total - 22)) - 1) & ~((1 << 23) - 1)
    return (absent & -absent).bit_length() - 1 if absent else None


def seed_and_fold():
    cases = 0
    for a, b in product(range(3, 7), range(2, 5)):
        n = 3**a * 5**b
        coins = divisors(n)[:-1]
        total = sum(coins)
        assert set(holes(coins)) == FRINGE | {total - j for j in FRINGE}
        cases += 1
    for b in range(2, 6):
        assert not reachable(divisors(9 * 5**b)[:-1], 36) >> 36
    for a in range(3, 8):
        assert not reachable(divisors(3**a * 5)[:-1], 26) >> 26
    print("explicit rectangles", cases, "fringe", sorted(FRINGE),
          "exponent-two 3-side misses 36; exponent-one 5-side misses 26")

    seed = divisors(675)[:-1]
    stats = [0, 0, 0]
    boundaries = []
    for p in range(7, 312, 2):
        if not prime(p):
            continue
        g = sum(seed) - 2 * p
        original = g >= 45
        stronger = g >= 22 and g not in DOUBLE
        center_hole = first_center_hole(seed + [p * c for c in seed])
        assert not original or stronger
        if stronger:
            assert center_hole is None
        if p > 210:
            assert (center_hole is None) == stronger
        stats[0] += original
        stats[1] += stronger and not original
        stats[2] += center_hole is not None
        if p >= 251:
            boundaries.append((p, g, original, stronger, center_hole))
    print("675 exterior primes 7..311; original passes, added passes, actual fails", stats)
    print("675 boundary (p,F-2p,original,refined,first actual seed-row hole)", boundaries)
    assert 675 + 135 + 25 + 15 + 3 == 3 * 277 + 22 == 853

    for g in range(46):
        f = sum(seed)
        t = f - g
        seed_bits = reachable(seed)
        both = seed_bits | seed_bits << t
        target = ((1 << (t + 23)) - 1) & ~((1 << (f - 22)) - 1)
        assert bool(both & target == target) == (g >= 22 and g not in DOUBLE)
    print("all 46 possible short overlaps tested; forbidden fringe sums", sorted(DOUBLE))

    repeated = [(675, 7**3), (675, 29**2), (2025, 43**2), (675, 7 * 11**2),
                (675, 7 * 2237)]
    for h, body in repeated:
        bag = [c * r for c, r in product(divisors(h)[:-1], divisors(body))]
        assert len(set(bag)) == len(bag) and max(bag) < h * body
        assert first_center_hole(bag) is None
    print("repeated and two-exterior actual seed-row centers", repeated)


def full_proper_rows():
    proper = divisors(675)[:-1]
    first_failed = None
    guaranteed = []
    above = []
    for p in range(7, 1000, 2):
        if not prime(p):
            continue
        coins = [*proper, 675, *(p * d for d in proper)]
        hole = first_center_hole(coins)
        if p <= sum(proper) - 45:
            assert hole is None
            guaranteed.append(p)
        elif hole is None:
            above.append(p)
        elif first_failed is None:
            first_failed = (p, hole)
    assert len(guaranteed) == 94 and first_failed == (521, 543) and above == [523]
    print("full proper rows at 675 with fresh p<1000, guaranteed",
          len(guaranteed), guaranteed[-1], "first failure", first_failed,
          "larger successful primes", above)
    for w, p, e in [(675, 509, 2), (675, 29, 3), (8775, 8539, 1)]:
        assert prime(p) and w % p and sigma(w) < 2*w and p <= sigma(w)-w-45
        full = divisors(w*p**e)[:-1]
        assert first_center_hole(full) is None
        print("full repeated or second-exterior center", w, p, e, sum(full))

    for j in (1, 2, 3):
        a = 4 * 5**(j-1) - 1
        b = max(3, 2 * 3**(j-1) - 1)
        g = 15**j
        h = 3**a * 5**b
        sig = ((3**(a+1)-1)//2) * ((5**(b+1)-1)//4)
        assert h % g == sig % g == 0 and h > g*(g+45)
        print("common seed", j, a, b, g, "forced larger primes", (g+1)//2,
              "strict prime threshold", sig-h-45)


def primitive_and_reserves():
    for n, fixed, expected in [
        (7425, (3, 5, 11), True), (78975, (3, 5, 13), True),
        (4725, (3, 5, 7), False),
    ]:
        ds = divisors(n)
        excess = sum(ds) - 2 * n
        primitive = excess > 0 and all(sigma(n // p) < 2 * (n // p) for p in fixed)
        ppower = max(d for d in ds if d % 3 == 0 and all(d % p for p in fixed if p != 3))
        qpower = max(d for d in ds if d % 5 == 0 and all(d % p for p in fixed if p != 5))
        body = n // (ppower * qpower)
        bound = sigma(body) * sigma(min(ppower, qpower))
        assert expected == primitive == (excess < bound)
        assert reachable(ds[:-1], excess) >> excess & 1
        print("deletion", n, "primitive", primitive, "excess", excess, "strict bound", bound)

    for n, q, expected in [
        (17_807_175, 3, 109544), (95_229_675, 3, 234722),
        (263925, 3, 1406), (263925, 5, 222),
    ]:
        ds = divisors(n)
        excess = sum(ds) - 2 * n
        bases = [p for p in ds if prime(p)]
        assert excess > 0 and all(sigma(n // p) < 2 * (n // p) for p in bases)
        m = n
        while m % q == 0:
            m //= q
        head = divisors(m)
        proper_sum = sum(head[:-1])
        assert excess < m
        raw = reachable(head[:-1], min(excess, proper_sum))
        lower = (excess - proper_sum + q - 1) // q
        target = reachable(divisors(n // q)[:-1], excess // q)
        minimum = next(y for y in range(max(0, lower), excess // q + 1)
                       if (target >> y) & (raw >> (excess - q * y)) & 1)
        assert minimum == expected
        print("exact least reserve", n, q, "size", minimum, "unscaled", excess - q * minimum)


if __name__ == "__main__":
    seed_and_fold()
    full_proper_rows()
    primitive_and_reserves()
