"""Select odd-square cores by their small-excess divisibility constraints and exhaust both final powers."""

from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
tail = run_path(str(root.parent / "two-arbitrary" / "solve.py"))
primes = tail["sieve"](12000)
middle = [p for p in primes if p >= 11]
rows = {5: (), 15: (13,), 23: (17,), 45: (19, 31, 43), 135: (109,)}


def make():
    inputs = defaultdict(set)
    for a in (4, 6, 8, 10, 12, 16, 20, 28):
        for b in (2, 4, 6, 8, 10, 14, 18, 26):
            M = 3**a * 7**b
            S = ((3 ** (a + 1) - 1) // 2) * ((7 ** (b + 1) - 1) // 6)
            for E, allowed in rows.items():
                if E % gcd(2 * M, S):
                    continue
                for exponents in ((2,), (2, 4, 6), (4, 2, 6)):
                    for skip in (0, 1, 3):
                        m, s = M, S
                        fs = []
                        for p in middle[skip:]:
                            if 4 * m > 12000 * (2 * m - s) or len(fs) == 100:
                                break
                            if p <= E and p not in allowed:
                                continue
                            for c in exponents:
                                z = p**c
                                v = (z * p - 1) // (p - 1)
                                H, T = m * z, s * v
                                if E % gcd(2 * H, T) == 0 and T < 2 * H:
                                    break
                            else:
                                continue
                            fs.append((p, c))
                            m, s = H, T
                            if len(fs) >= 2 and p > E and 4 * m <= 12000 * (2 * m - s):
                                inputs[a, b, tuple(fs)].add(E)
    return [(a, b, fs, sorted(es)) for (a, b, fs), es in sorted(inputs.items())]


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT.json").exists():
        raise SystemExit("Inspect the alert and enable assertions.")
    cores = make()
    blob = json.dumps(cores, separators=(",", ":")).encode()
    (root / "cores.json").write_bytes(blob + b"\n")
    summary = {e: Counter() for e in rows}
    ct = Counter()
    ranks = set()
    for a, b, fs, es in cores:
        m = 3**a * 7**b * prod(p**v for p, v in fs)
        s = (
            ((3 ** (a + 1) - 1) // 2)
            * ((7 ** (b + 1) - 1) // 6)
            * prod((p ** (v + 1) - 1) // (p - 1) for p, v in fs)
        )
        assert fs[-1][0] > max(es) and 4 * m <= 12000 * (2 * m - s)
        ranks.add(4 + len(fs))
        for e in es:
            summary[e]["cores"] += 1
            summary[e]["max_rank"] = max(summary[e]["max_rank"], 4 + len(fs))
        for p, c, q, Q, e in tail["scan_core"](m, s, fs[-1][0], es, primes, ct):
            (root / "ALERT.json").write_text(
                json.dumps(
                    dict(
                        a=a,
                        b=b,
                        fs=fs,
                        p=str(p),
                        c=c,
                        q=str(q),
                        Q=str(Q),
                        E=e,
                        n=str(m * p**c * Q),
                    )
                )
                + "\n"
            )
            raise ArithmeticError(
                "Independently verify primality, divisors and the witness."
            )
    result = {
        "cores": len(cores),
        "sha256": sha256(blob).hexdigest(),
        "ranks": sorted(ranks),
        "per_excess": summary,
        "counts": ct,
    }
    (root / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))
