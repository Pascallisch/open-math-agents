"""Seek a witness with exactly three squarefree primes above 211 and all others at most the cutoff."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import json, sys

here = Path(__file__).resolve().parent
old = run_path(str(here.parent / "three-large" / "three_large.py"))
sieve, upper = old["sieve"], old["index_bound"]


def bounded_primes(limit):
    """Odd-only blocks and compact prime indices keep the larger quotient search bounded in memory."""
    base = sieve(isqrt(limit))
    # The shared helper starts at 7, so add 3 and 5 for striking multiples.
    factors = [3, 5] + base
    output = array("I")
    for low in range(7, limit + 1, 2_000_000):
        high = min(low + 2_000_000, limit + 1)
        size = (high - low + 1) // 2
        mask = bytearray([1]) * size
        for prime in factors:
            if prime * prime >= high:
                break
            start = max(prime * prime, (low + prime - 1) // prime * prime)
            if start % 2 == 0:
                start += prime
            pos = (start - low) // 2
            if pos < size:
                mask[pos::prime] = bytes((size - 1 - pos) // prime + 1)
        output.extend(low + 2 * i for i, keep in enumerate(mask) if keep)
    return output


def correct_special(primes, k):
    special = [p for p in primes if p % 3 == 2]
    return len(special) <= 1 and (not special or special[0] % 9 == (5 if k % 2 else 2))


def run(limit, previous=97):
    rows = []
    stats = Counter()
    cores = [row for row in old["small_cores"](limit) if row[2][-1] > previous]
    options = sieve(max((entry[3] for entry in cores), default=223))
    for m, s, ps, rlo in cores:
        k = len(ps) + 3
        if previous >= 113 and not correct_special(ps, k):
            continue
        stats["cores"] += 1
        for r in options[bisect_right(options, 211) : bisect_right(options, rlo)]:
            assert r >= 223
            if previous >= 113 and not correct_special(ps + (r,), k):
                continue
            h = m * r
            v = s * (r + 1)
            if gcd(h, v) > 1 or v % 9 == 0 or 13 * v >= 18 * h:
                continue
            num, den = upper(h, v)
            pmax = (num + isqrt(2 * den * num)) // (2 * den - num)
            if pmax > r:
                rows.append((ps, r, h, v, pmax))
    maximum = max((row[-1] for row in rows), default=7)
    assert list(bounded_primes(300)) == sieve(300)
    primes = bounded_primes(maximum)
    for ps, r, h, v, cap in rows:
        stats["middle_prefixes"] += 1
        for ix in range(bisect_right(primes, r), bisect_right(primes, cap)):
            p = primes[ix]
            H = h * p
            S = v * (p + 1)
            if gcd(H, S) != 1 or S % 9 == 0:
                continue
            C = 3 * S - 4 * H
            assert C != 0
            # S-CX must be positive and divide K=3S^2-C(S+12).
            K = 3 * S * S - C * (S + 12)
            maximum = (S - 1) // C if C > 0 else (K - S) // (-C)
            X = 9
            a = 2
            while X <= maximum:
                stats["exact_tests"] += 1
                d = S - C * X
                if K % d == 0:
                    q, rem = divmod(3 * S * X - S - 12, d)
                    if rem == 0 and q > p:
                        assert (3 * X - 1) * S * (q + 1) == 4 * X * H * q + 12
                        stats["integral"] += 1
                        alert = {
                            "a": a,
                            "small": ps,
                            "r": r,
                            "p": p,
                            "q": str(q),
                            "N": str(X * H * q),
                        }
                        (here / "ALERT-primary.json").write_text(
                            json.dumps(alert) + "\n"
                        )
                        raise ArithmeticError("Verify the reported integral terminal.")
                X *= 3
                a += 1
        if stats["middle_prefixes"] % 100 == 0:
            print(dict(stats), flush=True)
    print(
        json.dumps(
            dict(
                ceiling=limit,
                largest_penultimate_cap=max((r[-1] for r in rows), default=None),
                counts=stats,
            ),
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect alerts and enable assertions.")
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Usage: search.py ceiling [earlier_ceiling]")
    previous = int(sys.argv[2]) if len(sys.argv) > 2 else 97
    if not 97 <= previous < int(sys.argv[1]):
        raise SystemExit("The ceilings must increase.")
    run(int(sys.argv[1]), previous)
