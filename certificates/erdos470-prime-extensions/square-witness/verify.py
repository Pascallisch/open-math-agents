"""Check the supplied square-core manifest with the independent two-prime-power verifier."""

from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
previous = run_path(str(root.parent / "two-arbitrary" / "verify.py"))
primes = previous["sieve"]
EXPECTED = "96d9e9b3e0d25d61a5df6082b3779790db3dadd8c9e04d3b98971d336de400aa"


def main():
    records = json.loads((root / "cores.json").read_text())
    raw = json.dumps(records, separators=(",", ":")).encode()
    assert sha256(raw).hexdigest() == EXPECTED and len(records) == 9487
    assert len(
        {(a, b, tuple(tuple(z) for z in fs)) for a, b, fs, es in records}
    ) == len(records)
    ct = Counter()
    by_E = Counter()
    for a, b, fs, targets in records:
        assert a % 2 == b % 2 == 0 and a >= 4 and b >= 2 and fs[-1][0] > max(targets)
        current = 7
        m = 3**a * 7**b
        s = sum(3**j for j in range(a + 1)) * sum(7**j for j in range(b + 1))
        for p, v in fs:
            assert p > current and previous["base"]["prime"](p) and v in (2, 4, 6)
            current = p
            m *= p**v
            s *= sum(p**j for j in range(v + 1))
        assert s % 2 == 1 and 4 * m <= 12000 * (2 * m - s)
        bits = 1
        for v in range(1, max(targets) + 1):
            if m % v == 0:
                bits |= bits << v
        assert all(not (bits >> e & 1) and e % gcd(2 * m, s) == 0 for e in targets)
        by_E.update(targets)
        limit = 4 * m // (2 * m - s)
        for p in primes[bisect_right(primes, current) : bisect_right(primes, limit)]:
            if s * (p + 1) >= 2 * m * p or s * p * p <= 2 * m * (p - 1) ** 2:
                continue
            active = tuple(e for e in targets if e % gcd(2 * m * p, s) == 0)
            if not active:
                continue
            ct["first_prime_choices"] += 1
            for z, q, Q, e in previous["all_last"](m, s, p, active, ct):
                assert 2 * m * z * Q + e == s * ((p * z - 1) // (p - 1)) * (
                    (q * Q - 1) // (q - 1)
                )
                if previous["is_provably_composite"](q):
                    ct["composites"] += 1
                    continue
                out = dict(
                    a=a,
                    b=b,
                    fs=fs,
                    p=str(p),
                    z=str(z),
                    q=str(q),
                    Q=str(Q),
                    e=e,
                    n=str(m * z * Q),
                )
                (root / "ALERT-independent.json").write_text(json.dumps(out) + "\n")
                raise ArithmeticError("Verify the suspected witness now.")
    print(
        "cores",
        len(records),
        "individual excesses",
        dict(sorted(by_E.items())),
        "counts",
        dict(ct),
        "candidates",
        0,
    )


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-independent.json").exists():
        raise SystemExit("Inspect the alert and enable assertions.")
    main()
