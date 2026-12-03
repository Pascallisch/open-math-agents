"""Cover the final primes above the finite sieve, using the narrow terminal quotient."""

from collections import Counter
from functools import lru_cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json
import sys

here = Path(__file__).resolve().parent
library = run_path(str(here / "exact.py"))
check, block = library["solve"], library["block"]
Q = 2**208
START = 100001


@lru_cache(None)
def delta(p, e):
    t = p ** (e + 1)
    return (Q + t - 1) // t


def cover(tail, cap, mins, counts, exactstats):
    ps = (3, 7) + tail
    # In the variable prefix the largest prime is unknown. Every fixed prime except 3
    # and also the prime 5 already have to be coprime to the divisor sum.
    bad = 5 * prod(ps[1:])

    @lru_cache(None)
    def admiss(i, e):
        p = ps[i]
        while e < 92:
            _, s, w, ok = block(p, e)
            if w <= 3 and ok and gcd(s, bad) == 1:
                break
            e += 2
        return e

    seen = set()

    def boxes(n, d, ex, free, loss):
        counts["boxes"] += 1
        u = 2 * d - n
        if u > 0:
            hi = min(cap, (2 * d) // u)
            if hi < START:
                return
        else:
            hi = cap
        # By the product inequality, L=n(Q-loss)/(d Q) is a lower index.
        lowgap = 2 * d * Q - n * (Q - loss)
        if lowgap <= 0:
            return
        numerator = 2 * d * Q
        lo = max(START, numerator // lowgap)
        if lo > hi:
            return
        if hi - lo <= 10 or not free:
            if not free:
                assert hi - lo <= 1, "a fixed prefix has one terminal quotient"
            for q in range(lo | 1, hi + 1, 2):
                # x >= numerator/lowgap and x <= q+136/(q+1).
                if numerator * (q + 1) > lowgap * (q * (q + 1) + 136):
                    continue
                if q in seen:
                    continue
                seen.add(q)
                counts["integers"] += 1
                if (
                    any(q % p == 0 for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31))
                    or pow(2, q - 1, q) != 1
                ):
                    continue
                counts["checked_terminals"] += 1
                check(tail + (q,), mins, exactstats)
            return
        i = min(free, key=lambda j: ps[j] ** (ex[j] + 1))
        p = ps[i]
        e = ex[i]
        t = p ** (e + 1)
        old = delta(p, e)
        _, s, w, ok = block(p, e)
        if w <= 3 and ok and gcd(s, bad) == 1:
            boxes(n * (t - 1), d * t, ex, tuple(j for j in free if j != i), loss - old)
        later = list(ex)
        later[i] = admiss(i, e + 2)
        boxes(n, d, later, free, loss - old + delta(p, later[i]))

    ex = tuple(admiss(i, mins.get(p, 2)) for i, p in enumerate(ps))
    boxes(
        prod(ps),
        prod(p - 1 for p in ps),
        ex,
        tuple(range(len(ps))),
        sum(delta(p, e) for p, e in zip(ps, ex)),
    )


def main(source, minfile):
    counts = Counter()
    exactstats = Counter()
    mins = {
        int(p): int(e) for p, e in (x.split() for x in minfile.read_text().splitlines())
    }
    mins.update({3: 4, 7: 10})
    for line in source.read_text().splitlines():
        *ps, cap = map(int, line.split())
        assert len(ps) == 25
        if cap < START:
            continue
        cover(tuple(ps), cap, mins, counts, exactstats)
        counts["prefixes"] += 1
        if counts["prefixes"] % 100 == 0:
            print(dict(counts), dict(exactstats), flush=True)
    print(json.dumps(dict(prefixes=counts, terminal=exactstats), sort_keys=True))


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect alerts and enable assertions.")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
