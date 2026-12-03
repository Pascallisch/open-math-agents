"""Independent large-final-prime projection by a logarithmic gap of order q^-3."""

from collections import Counter
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json
import sys

here = Path(__file__).resolve().parent
audit = run_path(str(here / "audit.py"))
B = 2**224
LOW = 100001


@lru_cache(400000)
def logunit(v):
    if v > B:
        return 0, 1
    # B log(v/(v-1)) = B sum_{j>=1} 1/(j v^j).
    x = v
    j = 1
    l = u = 0
    while x <= B:
        den = j * x
        l += B // den
        u += (B + den - 1) // den
        x *= v
        j += 1
    return l, u + 2


def proj(tail, cap, mins, good, stats, out):
    primes = (3, 7) + tail
    forbid = 5 * prod(primes[1:])
    dirs = []
    for p in primes:
        options = []
        for e in range(mins.get(p, 2), 512, 2):
            v = p ** (e + 1)
            if v > B:
                options.append((0, 1))
                break
            s, w, u = audit["geometry"](p, e)
            if u in good and w <= 3 and gcd(s, forbid) == 1:
                options.append(logunit(v))
        else:
            raise ArithmeticError("Missing unbounded terminal interval.")
        dirs.append(options)
    # G=log(2/I(h)); a free exponent contributes a nonnegative loss.
    a, b = logunit(8)
    for p in tail:
        l, u = logunit(p)
        a -= u
        b -= l
    seen = set()

    def visit(low, high, choices):
        stats["regions"] += 1
        if high <= 0:
            return
        first = max(LOW, B // high - 1)
        last = min(cap, B // low + 1) if low > 0 else cap
        if last < first:
            return
        if last - first <= 24:
            for q in range(first | 1, last + 1, 2):
                if q in seen:
                    continue
                # A fixed candidate must pass the strict log-gap bound.
                z, Z = logunit(q)
                if Z < low or z - (3 * B + q**3 - 1) // q**3 > high:
                    continue
                if pow(3, q - 1, q) != 1 or pow(5, q - 1, q) != 1:
                    continue
                seen.add(q)
                print("H", 0, *tail, q, file=out)
            return
        if not choices:
            raise ArithmeticError("Insufficient logarithm precision.")
        i = max(
            range(len(choices)), key=lambda j: dirs[choices[j][0]][choices[j][1]][1]
        )
        p, k = choices[i]
        opts = dirs[p]
        l, u = opts[k]
        others = choices[:i] + choices[i + 1 :]
        # Select this exponent. Remaining exponents of each free base range down to zero loss.
        visit(low + l, high, others)
        k += 1
        if k < len(opts) - 1:
            visit(low, high - u + opts[k][1], others + ((p, k),))
        elif k < len(opts):
            visit(low, high - u + opts[k][1], others)

    choices = tuple((j, 0) for j, c in enumerate(dirs) if len(c) > 1)
    visit(a, b + sum(c[0][1] for c in dirs), choices)
    stats["terminals"] += len(seen)


def main(source, minfile, target):
    mins, good = audit["read_minima"](minfile)
    stats = Counter()
    with target.open("w") as out:
        for line in reversed(source.read_text().splitlines()):
            *tail, cap = map(int, line.split())
            assert len(tail) == 25
            if cap < LOW:
                continue
            proj(tuple(tail), cap, mins, good, stats, out)
            stats["prefixes"] += 1
            if stats["prefixes"] % 100 == 0:
                print(dict(stats), flush=True)
    print(json.dumps(stats, sort_keys=True))


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Enable assertions and inspect alerts.")
    main(*(Path(x) for x in sys.argv[1:]))
