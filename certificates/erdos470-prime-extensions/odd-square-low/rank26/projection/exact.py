"""Verify a proposed support using exact prime-power arithmetic and the three-adic budget."""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json, sys

here = Path(__file__).resolve().parent
small_inert = [
    r
    for r in range(7, 2000, 2)
    if all(r % j for j in range(2, isqrt(r) + 1)) and pow(-30, (r - 1) // 2, r) == r - 1
]
inert = prod(small_inert)


# Reciprocity gives the character of -30 from an odd denominator coprime to 30.
def character(n):
    v = (-1 if n % 4 == 3 else 1) * (-1 if n % 8 in (3, 5) else 1)
    if n % 3 == 2:
        v = -v
    if n % 4 == 3:
        v = -v
    if n % 5 in (2, 3):
        v = -v
    return v


@lru_cache(maxsize=200000)
def block(p, e):
    x = p**e
    s = (p * x - 1) // (p - 1)
    t = s
    w = 0
    while t % 3 == 0:
        t //= 3
        w += 1
    return x, s, w, (t % 5 != 0 and character(t) == 1 and gcd(t, inert) == 1)


def solve(tail, minimum, stats):
    ps = (3, 7) + tail
    bad = 5 * prod(ps[1:])
    maxcost = []
    for p in ps:
        k = 0
        if p % 3 == 1:
            for t in (1, 2, 3):
                _, s, w, ok = block(p, 3**t - 1)
                if not ok or gcd(s, bad) > 1:
                    break
                assert w == t
                k = t
        maxcost.append(k)
    if sum(maxcost) < 3:
        stats["budget_excluded"] += 1
        return
    total_capacity = sum(maxcost)

    @lru_cache(None)
    def first(i, e, low, high):
        p = ps[i]
        # For a forced positive valuation, every nonempty admissible set is included.
        # Only skip up to the stated finite cutoff. Above it, keep the relaxation even
        # if the valuation or congruence is impossible, and test at a fixed corner.
        while e <= 90:
            n, s, w, ok = block(p, e)
            if low <= w <= high and ok and gcd(s, bad) == 1:
                return e, n, s
            e += 2
        n, s, _, _ = block(p, e)
        return e, n, s

    def visit(upper_n, upper_d, n, s, free, points, rem, capacity):
        stats["boxes"] += 1
        if upper_n <= 2 * upper_d or s - 2 * n > 135:
            return
        if s - 2 * n == 135:
            factors = tuple(points)
            if s != prod(block(p, e)[1] for p, e in zip(ps, factors)) or n != prod(
                p**e for p, e in zip(ps, factors)
            ):
                raise AssertionError("corner mismatch")
            (here / "ALERT-exact.json").write_text(
                json.dumps(dict(ps=ps, es=factors, N=str(n), sigma=str(s))) + "\n"
            )
            raise ArithmeticError("Independently verify the square and subset sums.")
        if s >= 2 * n or not free:
            return
        i = min(free, key=lambda j: ps[j] ** (points[j] + 1))
        p = ps[i]
        e = points[i]
        z, ss, w, ok = block(p, e)
        rest = tuple(j for j in free if j != i)
        leftover = capacity - maxcost[i]
        if ok and gcd(ss, bad) == 1 and w <= rem <= w + leftover:
            power = p * z
            visit(
                upper_n * (power - 1),
                upper_d * power,
                n,
                s,
                rest,
                points,
                rem - w,
                leftover,
            )
        step, next_n, next_s = first(
            i, e + 2, max(0, rem - leftover), min(rem, maxcost[i])
        )
        pts = list(points)
        pts[i] = step
        visit(
            upper_n,
            upper_d,
            n // z * next_n,
            s // ss * next_s,
            free,
            tuple(pts),
            rem,
            capacity,
        )

    entries = [
        first(
            i,
            minimum.get(p, 2),
            max(0, 3 - (total_capacity - maxcost[i])),
            min(3, maxcost[i]),
        )
        for i, p in enumerate(ps)
    ]
    visit(
        prod(ps),
        prod(p - 1 for p in ps),
        prod(z for e, z, s in entries),
        prod(s for e, z, s in entries),
        tuple(range(len(ps))),
        tuple(e for e, z, s in entries),
        3,
        total_capacity,
    )


def main(path, minfile):
    minimum = {
        int(p): int(e) for p, e in (s.split() for s in minfile.read_text().splitlines())
    }
    minimum.update({3: 4, 7: 10})
    stats = Counter()
    with path.open() as inp:
        for line in inp:
            kind, missing, *values = line.split()
            ps = tuple(map(int, values))
            assert len(ps) == 26 and all(p < q for p, q in zip(ps, ps[1:]))
            solve(ps, minimum, stats)
            stats["supports"] += 1
            if stats["supports"] % 1000 == 0:
                print(dict(stats), flush=True)
    print(json.dumps(dict(stats), sort_keys=True))


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect alerts and enable assertions.")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
