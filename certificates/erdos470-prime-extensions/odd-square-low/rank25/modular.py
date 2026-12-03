"""Use the exact 3-adic budget and forbidden divisors of sigma to prune exponent boxes."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
primary = run_path(str(root / "corners.py"))
pool = primary["pool"]
A, B = primary["A"], primary["B"]
geom = primary["geom"]


def check(ps, stats, hit, record_upper=None):
    forbid = 5 * prod(ps[1:])

    @lru_cache(None)
    def first(p, e, quota):
        while True:
            n, s = geom(p, e)
            if gcd(forbid, s) == 1:
                w = 0
                v = s
                while v % 3 == 0:
                    v //= 3
                    w += 1
                if w <= quota:
                    return e, n, s, w
            e += 2

    def visit(free, lower, quota, nfixed, sfixed):
        stats["regions"] += 1
        T = sfixed * prod(p for p, e in zip(ps, lower) if e is not None)
        D = nfixed * prod(p - 1 for p, e in zip(ps, lower) if e is not None)
        if T <= 2 * D:
            if T == 2 * D:
                assert not free
            elif record_upper is not None:
                record_upper(T, D)
            return
        least = [first(ps[i], lower[i], quota) for i in free]
        N = nfixed * prod(x[1] for x in least)
        S = sfixed * prod(x[2] for x in least)
        if S - 2 * N > 135:
            return
        if S - 2 * N == 135:
            hit(ps, N, S)
        if S >= 2 * N:
            assert not free or min(S // x[2] for x in least) > 135
            return
        if sum(v[3] for v in least) > quota:
            raises = []
            for i, x in zip(free, least):
                if x[3]:
                    z = first(ps[i], x[0], 0)
                    raises.append(Fraction(z[2] * x[1], z[1] * x[2]))
            # Leaving the largest jumps uncharged gives the weakest possible lower bound.
            raises.sort()
            adj = prod(
                raises[: len(raises) - min(len(raises), quota)], start=Fraction(1)
            )
            if S * adj.numerator > (2 * N + 135) * adj.denominator:
                stats["valuation_prunes"] += 1
                return
        pos = min(range(len(least)), key=lambda j: ps[free[j]] * least[j][1])
        i = free[pos]
        e, n, s, w = least[pos]
        rest = free[:pos] + free[pos + 1 :]
        new = list(lower)
        new[i] = None
        visit(rest, tuple(new), quota - w, nfixed * n, sfixed * s)
        new[i] = e + 2
        visit(free, tuple(new), quota, nfixed, sfixed)

    visit(tuple(range(len(ps))), (4, 2) + (2,) * (len(ps) - 2), 3, 1, 1)


def main():
    stats = Counter()
    digest = sha256()

    def fatal(ps, n, s):
        (root / "ALERT-modular.json").write_text(
            json.dumps(dict(ps=ps, n=str(n), sigma=str(s))) + "\n"
        )
        raise ArithmeticError("Verify the candidate.")

    def visit(start, k, n, d, ps):
        if k == 0:
            stats["supports"] += 1
            digest.update((" ".join(map(str, ps)) + "\n").encode())
            check((3, 7) + ps, stats, fatal)
            if stats["supports"] % 200 == 0:
                (root / "modular-status.json").write_text(
                    json.dumps(dict(stats)) + "\n"
                )
            return
        for i in range(start, len(pool) - k + 1):
            if 7 * n * A[i + k] * B[i] <= 8 * d * B[i + k] * A[i]:
                break
            visit(i + 1, k - 1, n * pool[i], d * (pool[i] - 1), ps + (pool[i],))

    visit(0, 25, 1, 1, ())
    print(dict(stats), "digest", digest.hexdigest())


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-modular.json").exists():
        raise SystemExit("Check the alert and assertions.")
    main()
