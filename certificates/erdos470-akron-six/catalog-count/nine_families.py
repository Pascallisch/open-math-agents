"""Count nine excluded six-prime families and independently audit archive membership."""

import argparse
import hashlib
import json
from bisect import bisect_right
from math import isqrt
from pathlib import Path

ARCHIVE_HASH = "fd15eec4fbc492b652498144f42e84b1f7e3076879a8fbb4ea636f4151ffba2d"
FIFTH_PRIMES = (3761, 3767, 3769, 3779, 3793, 3797, 3803, 3821, 3823)
PREFIX = b"3^e0 5^e1 7^e2 107^e3 "


def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def families():
    seed = 3**2 * 5 * 7 * 107
    seed_sigma = (1 + 3 + 3**2) * (5 + 1) * (7 + 1) * (107 + 1)
    upper_bounds = {}
    for p in FIFTH_PRIMES:
        m, sigma = seed * p, seed_sigma * (p + 1)
        deficiency = 2 * m - sigma
        assert deficiency > 0
        upper_bounds[p] = (sigma - 1) // deficiency
    primes = primes_through(max(upper_bounds.values()))
    assert set(FIFTH_PRIMES).issubset(primes)
    result = []
    for p, upper in upper_bounds.items():
        i, j = bisect_right(primes, p), bisect_right(primes, upper)
        assert i < j
        for q in (primes[i], primes[j - 1]):
            sigma = seed_sigma * (p + 1) * (q + 1)
            n = seed * p * q
            assert sigma > 2 * n
            inputs = [(3, 2), (5, 1), (7, 1), (107, 1), (p, 1), (q, 1)]
            for r, e in inputs:
                block = sum(r**b for b in range(e + 1))
                smaller = sum(r**b for b in range(e))
                assert sigma // block * smaller < 2 * (n // r)
        result.append(
            {"p": p, "first_q": primes[i], "last_q": primes[j - 1], "count": j - i}
        )
    return result


def membership(path):
    digest = hashlib.sha256()
    total = target = 0
    suffix = b""
    with path.open("rb") as src:
        while chunk := src.read(4 * 1024 * 1024):
            digest.update(chunk)
            segment = suffix + chunk
            end = segment.rfind(b"\n") + 1
            suffix = segment[end:]
            pos = 0
            while (hit := segment.find(PREFIX, pos, end)) >= 0:
                pos = hit + len(PREFIX)
                if hit and segment[hit - 1] != ord("\n"):
                    continue
                line = segment[hit : segment.index(b"\n", pos, end)]
                fields = line.split()
                total += 1
                if len(fields) != 6:
                    continue
                fifth = fields[4].removesuffix(b"^e4")
                assert fifth.isdigit()
                if int(fifth) in FIFTH_PRIMES:
                    target += 1
    assert not suffix and digest.hexdigest() == ARCHIVE_HASH
    return {
        "source_sha256": digest.hexdigest(),
        "four_prime_prefix_headers": total,
        "six_prime_headers_with_any_chosen_fifth_prime": target,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    args = parser.parse_args()
    rows = families()
    source = membership(args.records)
    assert source["six_prime_headers_with_any_chosen_fifth_prime"] == 0
    count = sum(row["count"] for row in rows)
    assert count == 295334
    print(
        json.dumps(
            {
                "families": rows,
                "absent_primitive_abundant_integers": count,
                "archive_membership": source,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
