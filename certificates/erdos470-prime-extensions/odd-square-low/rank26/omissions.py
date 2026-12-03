"""Check every exponent on opposite support enumerations for a specified missing prime."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
import json
import sys

here = Path(__file__).resolve().parent


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def bound(k, omit):
    pool = [
        p for p in range(109, 401) if (p == 109 or p > 135) and p != omit and prime(p)
    ]
    index = prod((Fraction(p, p - 1) for p in pool[: k - 1]), start=Fraction(7, 4))
    assert index < 2
    return (2 * index.denominator - 1) // (2 * index.denominator - index.numerator)


def supports(k, omit, direction):
    cap = bound(k, omit)
    forced = tuple(p for p in range(109, omit) if (p == 109 or p > 135) and prime(p))
    pool = [p for p in range(omit + 1, cap + 1) if p > 135 and prime(p)]
    n = 7 * prod(forced)
    d = 8 * prod(p - 1 for p in forced)
    num = [1]
    den = [1]
    for p in pool:
        num.append(num[-1] * p)
        den.append(den[-1] * (p - 1))

    def forward(lo, remaining, a, b, chosen):
        if remaining == 0:
            yield forced + chosen
            return
        for i in range(lo, len(pool) - remaining + 1):
            if a * num[i + remaining] * den[i] <= b * den[i + remaining] * num[i]:
                break
            p = pool[i]
            yield from forward(i + 1, remaining - 1, a * p, b * (p - 1), chosen + (p,))

    def backward(hi, remaining, a, b, chosen):
        if remaining == 0:
            yield forced + chosen[::-1]
            return
        for i in range(remaining - 1, hi):
            p = pool[i]
            if a * p * num[remaining - 1] <= b * (p - 1) * den[remaining - 1]:
                break
            yield from backward(i, remaining - 1, a * p, b * (p - 1), chosen + (p,))

    count = k - len(forced)
    if direction == "first":
        yield from forward(0, count, n, d, ())
    else:
        yield from backward(len(pool), count, n, d, ())


def run(direction, omit):
    check = run_path(
        str(
            here.parent
            / "rank25"
            / ("modular.py" if direction == "first" else "independent.py")
        )
    )
    stats = Counter()
    digest = sha256()
    rows = sorted(supports(26, omit, direction))
    for tail in rows:
        digest.update((" ".join(map(str, tail)) + "\n").encode())
        ps = (3, 7) + tail

        def hit(*args):
            (here / ("ALERT-" + direction + "-" + str(omit) + ".txt")).write_text(
                str(args) + "\n"
            )
            raise ArithmeticError("Verify the reported odd square.")

        if direction == "first":
            check["check"](ps, stats, hit)
        else:
            check["inspect"](ps, (4, 2) + (2,) * 26, 135, stats, hit)
    print(
        json.dumps(
            dict(
                direction=direction,
                first_omitted=omit,
                largest_cap=bound(26, omit),
                supports=len(rows),
                regions=stats["regions"],
                digest=digest.hexdigest(),
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect any candidate alert and enable assertions.")
    mode = sys.argv[1]
    assert mode in ("first", "second")
    for value in map(int, sys.argv[2:]):
        run(mode, value)
