"""Construct deficient cores for the last-two-prime, repeated-terminal witness test."""

from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
base = run_path(str(root.parent / "signed-excess/last.py"))
rows = base["rows"]
table = base["primes"](40000)


def digest(data):
    return sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()


def build():
    selected = defaultdict(set)
    for a in range(4, 11):
        for b in range(2, 7):
            M = 3**a * 7**b
            S = ((3 ** (a + 1) - 1) // 2) * ((7 ** (b + 1) - 1) // 6)
            for e, allowed in rows.items():
                if e % gcd(2 * M, S):
                    continue
                for skip in (0, 1, 2, 4, 8):
                    fs = []
                    m = M
                    s = S
                    for p in table[skip:]:
                        d = 2 * m - s
                        assert d > 0
                        if 4 * m > 20000 * d:
                            break
                        if len(fs) >= 4:
                            selected[a, b, tuple(fs)].add(e)
                        if len(fs) == 64:
                            break
                        if (
                            (p <= e and p not in allowed)
                            or e % gcd(2 * m * p, s * (p + 1))
                            or s * (p + 1) >= 2 * m * p
                        ):
                            continue
                        fs.append(p)
                        m *= p
                        s *= p + 1
    out = [(a, b, fs, sorted(es)) for (a, b, fs), es in sorted(selected.items())]
    (root / "cores.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    return out


def scan():
    inp = build()
    stats = Counter()
    for a, b, fs, es in inp:
        m = 3**a * 7**b * prod(fs)
        s = (
            ((3 ** (a + 1) - 1) // 2)
            * ((7 ** (b + 1) - 1) // 6)
            * prod(p + 1 for p in fs)
        )
        d = 2 * m - s
        lo = max(fs[-1], s // d)
        hi = (2 * m + s - 1) // d
        assert hi < 20000
        for p in table[bisect_right(table, lo) : bisect_right(table, hi)]:
            H = m * p
            S = s * (p + 1)
            delta = 2 * H - S
            assert delta > 0
            active = [e for e in es if e < p and e % gcd(2 * H, S) == 0]
            if not active:
                continue
            stats["core_prime_pairs"] += 1
            stats["excesses_on_pairs"] += len(active)
            q, K = divmod(2 * H, delta)
            if not K or q <= p:
                continue
            stats["quotients_above_p"] += 1
            for e in active:
                G, rem = divmod(delta + e, K)
                if rem or G < q + 1:
                    continue
                Q = 1 + (q - 1) * G
                power = Q
                c = 0
                while power % q == 0:
                    power //= q
                    c += 1
                if power == 1 and c >= 2:
                    (root / "ALERT.json").write_text(
                        json.dumps(
                            {
                                "a": a,
                                "b": b,
                                "fs": fs,
                                "p": str(p),
                                "q": str(q),
                                "c": c,
                                "e": e,
                                "n": str(H * Q),
                            }
                        )
                        + "\n"
                    )
                    raise ArithmeticError("Check terminal primality and the candidate.")
    report = {
        "cores": len(inp),
        "core_excesses": sum(len(es) for a, b, fs, es in inp),
        "cofactor_ranks": sorted({len(fs) + 2 for a, b, fs, es in inp}),
        "sha256": digest(inp),
        "counts": dict(stats),
    }
    (root / "main.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT.json").exists():
        raise SystemExit("Inspect saved candidates and assertions.")
    scan()
