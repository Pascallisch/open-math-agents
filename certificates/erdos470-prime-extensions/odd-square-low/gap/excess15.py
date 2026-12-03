"""Exhaust five square cofactor primes for excess 15 at arbitrary seed powers."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
import json
import sys

here = Path(__file__).resolve().parent
border = run_path(str(here.parent / "norm" / "border.py"))


def finite(p, e):
    return Fraction(p ** (e + 1) - 1, p ** (e + 1))


def ceiling(R, method):
    assert R != 2
    if R < 2:
        return R
    best = Fraction(0)
    if method == "diagonal":
        a, b = 4, 10
        while R * finite(3, a) * finite(7, b) < 2:
            a += 2
            b += 2
        for p, minimum, stop, other, other_min in ((3, 4, a, 7, 10), (7, 10, b, 3, 4)):
            for e in range(minimum, stop, 2):
                limit = R * finite(p, e)
                assert limit != 2
                if limit < 2:
                    best = max(best, limit)
                    continue
                f = other_min
                while limit * finite(other, f) < 2:
                    best = max(best, limit * finite(other, f))
                    f += 2
    else:

        def split(fixed, free):
            upper = R * prod(finite(p, e) for p, e in fixed)
            assert upper != 2
            if upper < 2:
                return upper
            lower = upper * prod(finite(p, e) for p, e in free)
            assert lower != 2
            if lower > 2:
                return Fraction(0)
            p, e = min(free, key=lambda item: item[0] ** (item[1] + 1))
            rest = tuple(item for item in free if item != (p, e))
            return max(
                split(fixed + ((p, e),), rest), split(fixed, rest + ((p, e + 2),))
            )

        best = split((), ((3, 4), (7, 10)))
    return best


def run(ledger, rank, mode, limit):
    groups = [[], []]
    with ledger.open() as lines:
        for line in lines:
            p, mask = map(int, line.split())
            if p > limit:
                break
            if mask & 2 and (p == 13 or p > 15):
                groups[int(p % 3 == 1)].append(p)
    stats = Counter()
    digest = sha256()
    checks = []
    scope = []

    def walk(ps, remaining, R):
        j = len(ps)
        if sum(remaining) == 0:
            assert R > 2
            checks.append(ps)
            return
        H = ceiling(R, mode)
        if H == 0:
            return
        k = sum(remaining)
        cap = (2 * k * H.denominator - 1) // (2 * H.denominator - H.numerator)
        stats["largest_cap"] = max(stats["largest_cap"], cap)
        if cap > limit:
            scope.append((ps, remaining, cap))
            return
        prev = ps[-1] if j else 7
        for cls, left in enumerate(remaining):
            if not left:
                continue
            group = groups[cls]
            rest = list(remaining)
            rest[cls] -= 1
            for p in group[bisect_right(group, prev) : bisect_right(group, cap)]:
                after = R * Fraction(p * p + p + 1, p * p)
                upper = after
                for g, s in zip(groups, rest):
                    start = bisect_right(g, p)
                    if start + s > len(g):
                        raise ValueError("Enlarge the prime sieve for a tail majorant.")
                    upper *= prod(
                        (Fraction(t * t + t + 1, t * t) for t in g[start : start + s]),
                        start=Fraction(1),
                    )
                if upper <= 2:
                    break
                walk(ps + (p,), tuple(rest), after)

    walk((), (rank - 1, 1), Fraction(7, 4))
    for ps in sorted(checks):
        assert len(ps) == rank and len(set(ps)) == rank
        digest.update((" ".join(map(str, ps)) + "\n").encode())
        m = prod(p * p for p in ps)
        s = prod(p * p + p + 1 for p in ps)
        for X, Y in border["seed_forward" if mode == "diagonal" else "seed_backward"](
            s, m, 15
        ):
            assert (3 * X - 1) * (7 * Y - 1) * s == 12 * (2 * X * Y * m + 15)
            (here / "ALERT-seed.json").write_text(
                json.dumps(dict(N=str(X * Y * m), X=str(X), Y=str(Y), support=ps, E=15))
                + "\n"
            )
            raise ArithmeticError("Check the witness immediately.")
    out = dict(
        rank=rank,
        method=mode,
        supports=len(checks),
        digest=digest.hexdigest(),
        largest_cap=stats["largest_cap"],
        unresolved=len(scope),
        largest_unresolved=sorted(scope, key=lambda row: row[-1], reverse=True)[:3],
    )
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect any alert and enable assertions.")
    assert sys.argv[3] in ("diagonal", "boxes")
    run(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]))
