"""Independently test every selected input with a direct prime loop and excess recurrence."""

from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent


def prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def direct(P, S, p, targets):
    delta = 2 * P - S
    assert delta > 0
    # q>p gives 1 <= 2P-delta*q <= (delta+E)/(p+2).
    width = (delta + max(targets)) // (p + 2)
    low = max(p + 1, (2 * P - width + delta - 1) // delta)
    for q in range(low, (2 * P - 1) // delta + 1):
        v = S - delta * q
        c = 1
        while v <= max(targets):
            if c >= 2 and v in targets:
                yield q, c, v
            v = q * v + S
            c += 1


def check():
    assert (7, 2, 36) in direct(45, 78, 5, (36,))
    goals = {2, 6, 14, 18, 26, 42, 54, 126}
    manifest = json.loads((root / "cores.json").read_text())
    expected = json.loads((root / "main.json").read_text())
    data = json.dumps(manifest, separators=(",", ":")).encode()
    assert (
        sha256(data).hexdigest()
        == expected["sha256"]
        == "904e641b3326bbb1cc8205e630f39b54ea23dd133d1f93e0e72be92ddffd2162"
    )
    assert (
        len({(a, b, tuple(fs)) for a, b, fs, es in manifest})
        == len(manifest)
        == expected["cores"]
    )
    primes = [p for p in range(11, 20002, 2) if prime(p)]
    ct = Counter()
    ranks = set()
    for a, b, fs, es in manifest:
        assert (
            a >= 4
            and b >= 2
            and 4 <= len(fs) <= 64
            and list(fs) == sorted(set(fs))
            and all(prime(p) for p in fs)
        )
        x, y = 3**a, 7**b
        m = x * y * prod(fs)
        s = (
            sum(3**j for j in range(a + 1))
            * sum(7**j for j in range(b + 1))
            * prod(p + 1 for p in fs)
        )
        assert s < 2 * m and 4 * m <= 20000 * (2 * m - s)
        assert set(es) <= goals and all(e % gcd(2 * m, s) == 0 for e in es)
        # Directly check low-gap compatibility from the actual divisors up to 126.
        bits = 1
        for v in range(1, min(126, max(es)) + 1):
            if m % v == 0:
                bits |= bits << v
        assert all(not (bits >> e & 1) for e in es)
        ct["core_excesses"] += len(es)
        ranks.add(len(fs) + 2)
        for p in primes[
            bisect_right(primes, fs[-1]) : bisect_right(primes, 4 * m // (2 * m - s))
        ]:
            P = m * p
            S = s * (p + 1)
            delta = 2 * P - S
            if delta <= 0 or s * (p + 1) <= 2 * m * (p - 1):
                continue
            allowed = [e for e in es if e < p and e % gcd(2 * P, S) == 0]
            if not allowed:
                continue
            ct["core_prime_pairs"] += 1
            ct["excesses_on_pairs"] += len(allowed)
            for q, c, e in direct(P, S, p, allowed):
                (root / "ALERT-independent.json").write_text(
                    json.dumps(
                        dict(
                            a=a,
                            b=b,
                            fs=fs,
                            p=str(p),
                            q=str(q),
                            c=c,
                            e=e,
                            n=str(P * q**c),
                        )
                    )
                    + "\n"
                )
                raise ArithmeticError("Check this terminal candidate independently.")
    assert ct["core_excesses"] == expected["core_excesses"]
    assert sorted(ranks) == expected["cofactor_ranks"]
    for k in ("core_prime_pairs", "excesses_on_pairs"):
        assert expected["counts"][k] == ct[k]
    print(
        "cores",
        len(manifest),
        "cofactor ranks",
        min(ranks),
        "through",
        max(ranks),
        dict(ct),
        "integral candidates",
        0,
    )


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-independent.json").exists():
        raise SystemExit("Inspect any saved candidate and enable assertions.")
    check()
