"""Exhaust the smallest remaining all-squared ranks for E=15,23,45."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from hashlib import sha256
from math import prod
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
CASES = (
    (15, 0, 4, 2, (13,), 1),
    (23, 0, 62, 4, (17,), 0),
    (45, 0, 8, 1, (19, 31, 43), 2),
    (45, 1, 24, 1, (19, 31, 43), 1),
)


def supports(groups, counts, reverse):
    powers = [[p * p for p in group] for group in groups]
    sigmas = [
        [d + p + 1 for d, p in zip(ds, group)] for ds, group in zip(powers, groups)
    ]
    prefix = []
    for ds, ss in zip(powers, sigmas):
        n = [1]
        d = [1]
        for x, y in zip(ss, ds):
            n.append(n[-1] * x)
            d.append(d[-1] * y)
        prefix.append((n, d))
    primes = [
        (p, j, i) for j, values in enumerate(groups) for i, p in enumerate(values)
    ]
    primes.sort(reverse=reverse)

    def walk(pos, need, num, den, chosen):
        if not sum(need):
            if num > den:
                yield tuple(sorted(chosen))
            return
        while pos < len(primes):
            p, j, i = primes[pos]
            left = need[j]
            if left:
                yield from take(pos, need, num, den, chosen, p, j, i)
            pos += 1

    def take(pos, need, num, den, chosen, p, j, i):
        high = num * sigmas[j][i]
        low = den * powers[j][i]
        rest = list(need)
        rest[j] -= 1
        for z, count in enumerate(rest):
            if not count:
                continue
            n, d = prefix[z]
            if reverse:
                if bisect_left(groups[z], p) < count:
                    return
                high *= n[count]
                low *= d[count]
            else:
                first = bisect_right(groups[z], p)
                last = first + count
                if last > len(groups[z]):
                    return
                high *= n[last] * d[first]
                low *= d[last] * n[first]
        if high > low:
            yield from walk(
                pos + 1,
                tuple(rest),
                num * sigmas[j][i],
                den * powers[j][i],
                chosen + (p,),
            )

    yield from walk(0, counts, 7, 8, ())


def seed_forward(u, t, E):
    # X=3^a, Y=7^b. A X Y - B X - C Y + F = 0.
    A = 21 * u - 24 * t
    B, C, F = 3 * u, 7 * u, u - 12 * E
    assert A > 0 and B * C - A * F > 0
    Y = 49
    while A * Y <= B:
        Y *= 49
    xmax = (C * Y - F) // (A * Y - B)
    X = 81
    while X <= xmax:
        if A * X > C:
            y, rem = divmod(B * X - F, A * X - C)
            if rem == 0 and y >= 49:
                v = y
                while v % 49 == 0:
                    v //= 49
                if v == 1:
                    yield X, y
        X *= 9


def seed_backward(u, t, E):
    # Fix Y in increasing order instead. Stop once even X just above the limiting root will overrun.
    X = 81
    while (3 * X - 1) * 7 * u <= 24 * X * t:
        X *= 9
    Y = 49
    while (3 * X - 1) * (7 * Y - 1) * u <= 12 * (2 * X * Y * t + E):
        den = 3 * (7 * Y - 1) * u - 24 * Y * t
        if den > 0:
            x, rem = divmod((7 * Y - 1) * u + 12 * E, den)
            if rem == 0 and x >= 81:
                z = x
                while z % 9 == 0:
                    z //= 9
                if z == 1:
                    yield x, Y
        Y *= 49


def run(ledger, reverse):
    pool = []
    with ledger.open() as lines:
        for line in lines:
            p, mask = map(int, line.split())
            if p > 100000:
                break
            pool.append((p, mask))
    for E, j, k, bit, low, special_count in CASES:
        counts = (k - special_count, special_count)
        groups = [
            [
                p
                for p, mask in pool
                if mask & bit and (p > E or p in low) and int(p % 3 == 1) == z
            ]
            for z in range(2)
        ]
        caps = []
        for i, count in enumerate(counts):
            if not count:
                caps.append(0)
                continue
            indices = [
                Fraction(p * p + p + 1, p * p)
                for z, group in enumerate(groups)
                for p in group[: counts[z] - int(i == z)]
            ]
            R = prod(indices, start=Fraction(7, 4))
            assert R < 2
            cap = (2 * R.denominator - 1) // (2 * R.denominator - R.numerator)
            caps.append(cap)
        assert max(caps) < 100000
        groups = [[p for p in group if p <= cap] for group, cap in zip(groups, caps)]
        cases = sorted(supports(groups, counts, reverse))
        h = sha256()
        for ps in cases:
            h.update((" ".join(map(str, ps)) + "\n").encode())
            t = prod(p * p for p in ps)
            u = prod(p * p + p + 1 for p in ps)
            for X, Y in (seed_backward if reverse else seed_forward)(u, t, E):
                assert (3 * X - 1) * (7 * Y - 1) * u == 12 * (2 * X * Y * t + E)
                (here / "ALERT-border.json").write_text(
                    json.dumps(dict(E=E, X=str(X), Y=str(Y), ps=ps)) + "\n"
                )
                raise ArithmeticError("Verify the reported square and subset sums.")
        print(
            json.dumps(
                dict(
                    E=E,
                    j=j,
                    k=k,
                    ordinary_cap=caps[0],
                    special_cap=caps[1],
                    supports=len(cases),
                    digest=h.hexdigest(),
                    direction="backward" if reverse else "forward",
                )
            ),
            flush=True,
        )


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect candidate alerts and enable assertions.")
    # 3^4 7^2 5^2 has actual excess 15357; both independent seed-power searches must recover it.
    for check in (seed_forward, seed_backward):
        assert (81, 49) in check(31, 25, 15357)
    assert sys.argv[2] in ("forward", "backward")
    run(Path(sys.argv[1]), sys.argv[2] == "backward")
