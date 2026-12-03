"""Bound the last cofactor prime at rank 26 for each of the 10880 crossing supports."""

from collections import Counter
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
import sys

here = Path(__file__).resolve().parent


def first_supports(project):
    pool, A, B = (project[k] for k in ("pool", "A", "B"))

    def visit(index, left, num, den, ps):
        if left == 0:
            yield ps
            return
        for i in range(index, len(pool) - left + 1):
            if 7 * num * A[i + left] * B[i] <= 8 * den * B[i + left] * A[i]:
                break
            yield from visit(
                i + 1, left - 1, num * pool[i], den * (pool[i] - 1), ps + (pool[i],)
            )

    yield from visit(0, 25, 1, 1, ())


def last_supports(project):
    prime = project["prime"]
    primes = [p for p in range(109, 572) if (p == 109 or p > 135) and prime(p)]
    needed = tuple(primes[:9])
    rest = primes[9:]
    lo = [prod(rest[:k]) for k in range(17)]
    hi = [prod(p - 1 for p in rest[:k]) for k in range(17)]

    def backward(end, k, n, d, ps):
        if k == 0:
            yield needed + tuple(reversed(ps))
            return
        for i in range(k - 1, end):
            q = rest[i]
            if n * q * lo[k - 1] <= d * (q - 1) * hi[k - 1]:
                break
            yield from backward(i, k - 1, n * q, d * (q - 1), ps + (q,))

    yield from backward(
        len(rest), 16, 7 * prod(needed), 8 * prod(p - 1 for p in needed), ()
    )


def run(which):
    project = run_path(
        str(
            here.parent
            / "rank25"
            / ("modular.py" if which == "first" else "independent.py")
        )
    )
    if which == "first":
        supports = first_supports(project["primary"])
    else:
        supports = last_supports(project)
    stats = Counter()
    rec = []

    def hit(*args):
        (here / ("ALERT-" + which + ".txt")).write_text(str(args) + "\n")
        raise ArithmeticError("Check the rank-25 lower-corner candidate.")

    for tail in supports:
        ps = (3, 7) + tail
        upper = 0

        def bound(n, d):
            nonlocal upper
            assert n < 2 * d
            upper = max(upper, (2 * d - 1) // (2 * d - n))

        if which == "first":
            project["check"](ps, stats, hit, bound)
        else:
            project["inspect"](ps, (4, 2) + (2,) * 25, 135, stats, hit, bound)
        assert upper > 0
        rec.append((tail, upper))
    rec.sort()
    assert len(rec) == 10880
    digest = sha256()
    for ps, q in rec:
        digest.update((" ".join(map(str, ps)) + "\n").encode())
    assert (
        digest.hexdigest()
        == "ba13be69aef1f93c95936b77382a2b1a5e12c6a8482bd11d1dbc9a81c9a52112"
    )
    alltext = "".join(" ".join(map(str, ps)) + "\t" + str(q) + "\n" for ps, q in rec)
    (here / ("caps-" + which + ".tsv")).write_text(alltext)
    best = sorted(rec, key=lambda row: row[1], reverse=True)[:3]
    print(
        which,
        "prefixes",
        len(rec),
        "counters",
        dict(stats),
        "maximum",
        best,
        "digest",
        sha256(alltext.encode()).hexdigest(),
    )


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect candidate alerts; assertions required.")
    assert sys.argv[1:] in (["first"], ["second"])
    run(sys.argv[1])
