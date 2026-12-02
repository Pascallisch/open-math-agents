"""Test a six-prime primitive abundant integer for membership in the Akron archive."""

import argparse
import hashlib
import json
import mmap
import re
import tempfile
from math import isqrt, prod
from pathlib import Path

FACTORS = {3: 2, 5: 1, 7: 1, 107: 1, 3761: 1, 3767: 1}
EXCESS_SUBSET = (
    212515305,
    25393347,
    14167687,
    237321,
    56505,
    2247,
    1605,
    749,
    535,
    315,
    107,
    105,
    63,
    45,
    35,
    15,
    7,
    5,
    3,
    1,
)
ARCHIVE_SHA256 = "fd15eec4fbc492b652498144f42e84b1f7e3076879a8fbb4ea636f4151ffba2d"
TOKEN = re.compile(rb"(q|[0-9]+)\^e([0-9]+)")
EXPONENTS = re.compile(rb"\s*\{([0-9]+(?:, [0-9]+)*), \}")


def arithmetic():
    for p in FACTORS:
        assert all(p % d for d in range(2, isqrt(p) + 1))
    n = prod(p**a for p, a in FACTORS.items())
    divisors = [1]
    for p, a in FACTORS.items():
        divisors = [d * p**i for d in divisors for i in range(a + 1)]
    assert len(divisors) == len(set(divisors)) == prod(a + 1 for a in FACTORS.values())
    assert max(divisors) == n and all(n % d == 0 for d in divisors)
    sigma = sum(divisors)
    deficiencies = []
    for p in FACTORS:
        m = n // p
        deficiencies.append(2 * m - sum(d for d in divisors if m % d == 0))
    assert all(d > 0 for d in deficiencies)
    assert sigma > 2 * n and sum(EXCESS_SUBSET) == sigma - 2 * n
    assert len(set(EXCESS_SUBSET)) == len(EXCESS_SUBSET)
    assert all(0 < d < n and n % d == 0 for d in EXCESS_SUBSET)
    return {
        "n": n,
        "sigma": sigma,
        "excess": sigma - 2 * n,
        "deficiencies": deficiencies,
        "excess_subset": EXCESS_SUBSET,
    }


def matching_header_offsets(data):
    # At most one q occurs in a header. One of these two primes must be fixed,
    # even if the fields are reordered or q is moved into an interior position.
    seen = set()
    for needle in (b"3761^e", b"3767^e"):
        pos = 0
        while (hit := data.find(needle, pos)) >= 0:
            pos = hit + len(needle)
            if hit and data[hit - 1 : hit] not in (b" ", b"\n"):
                continue
            # Bound the reverse search so its offset within the slice fits a
            # signed 32-bit integer on older mmap implementations.
            left = hit
            while left:
                a = max(0, left - 65536)
                newline = data.rfind(b"\n", a, left)
                if newline >= 0:
                    start = newline + 1
                    break
                left = a
            else:
                start = 0
            if start not in seen:
                seen.add(start)
                yield start


def membership(path, check_digest):
    counts = {
        "headers_with_a_required_large_prime": 0,
        "six_field_support_matches": 0,
        "support_and_range_matches": 0,
        "matching_exponent_rows": 0,
    }
    with (
        path.open("rb") as f,
        mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data,
    ):
        if check_digest:
            assert hashlib.sha256(data).hexdigest() == ARCHIVE_SHA256
        for start in matching_header_offsets(data):
            data.seek(start)
            parts = data.readline().strip().split()
            tokens = [TOKEN.fullmatch(part) for part in parts]
            assert all(tokens), (start, parts)
            counts["headers_with_a_required_large_prime"] += 1
            if len(parts) != 6:
                continue
            assert [int(m[2]) for m in tokens] == list(range(6)), (start, parts)
            fields = [None if m[1] == b"q" else int(m[1]) for m in tokens]
            assert fields.count(None) <= 1, (start, parts)
            fixed = [p for p in fields if p is not None]
            if len(set(fixed)) != len(fixed) or not set(fixed).issubset(FACTORS):
                continue
            counts["six_field_support_matches"] += 1
            if None in fields:
                (q,) = set(FACTORS) - set(fixed)
                line = re.fullmatch(rb"q: (\d+) -> (\d+)", data.readline().strip())
                assert line, (start, parts)
                if not int(line[1]) <= q <= int(line[2]):
                    continue
                fields[fields.index(None)] = q
            counts["support_and_range_matches"] += 1
            assert data.readline().startswith(b"With {"), (start, parts)
            target = [FACTORS[p] for p in fields]
            while (row := EXPONENTS.fullmatch(data.readline().rstrip())) is not None:
                if list(map(int, row[1].split(b", "))) == target:
                    counts["matching_exponent_rows"] += 1
    return counts


def self_test():
    rows = [
        ("3 5 7 107 3761 3767", "", [2, 1, 1, 1, 1, 1]),
        ("3767 3 q 107 7 5", "q: 3761 -> 3761\n", [1, 2, 1, 1, 1, 1]),
        ("3761 3 q 107 7 5", "q: 3 -> 3675\n", [1, 2, 1, 1, 1, 1]),
        ("3761 3 3767 107 7 5", "", [1, 1, 1, 1, 1, 1]),
        ("13761 3 3767 107 7 5", "", [1, 2, 1, 1, 1, 1]),
        ("3761 3 3761 107 7 5", "", [1, 2, 1, 1, 1, 1]),
    ]
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "test.txt"
        with p.open("w") as f:
            for support, interval, e in rows:
                print(
                    " ".join(f"{v}^e{i}" for i, v in enumerate(support.split())), file=f
                )
                f.write(interval)
                f.write("With {e0, e1, e2, e3, e4, e5, }\n")
                f.write("     {" + ", ".join(map(str, e)) + ", }\n\n")
        assert membership(p, False) == {
            "headers_with_a_required_large_prime": 6,
            "six_field_support_matches": 4,
            "support_and_range_matches": 3,
            "matching_exponent_rows": 2,
        }
    assert arithmetic()["n"] == 477521890335


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("Synthetic membership and divisor checks passed.")
    if args.records:
        result = {"arithmetic": arithmetic(), "archive": membership(args.records, True)}
        print(json.dumps(result, indent=2))
        assert result["archive"]["matching_exponent_rows"] == 0
    if not args.records and not args.self_test:
        parser.error("Supply records.txt or --self-test.")


if __name__ == "__main__":
    main()
