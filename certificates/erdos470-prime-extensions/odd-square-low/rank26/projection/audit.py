"""Check every skipped low exponent independently and audit the shortlisted supports."""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import json, sys

here = Path(__file__).resolve().parent
inspect = run_path(str(here.parent.parent / "rank25" / "independent.py"))["inspect"]

divisors = [
    r for r in range(7, 20001, 2) if all(r % a for a in range(3, isqrt(r) + 1, 2))
]
forbidden = prod(r for r in divisors if r == 7 or pow(-30, r // 2, r) != 1)


def v3(n):
    w = 0
    while n % 3 == 0:
        n //= 3
        w += 1
    return w, n


@lru_cache(maxsize=200000)
def geometry(p, e):
    # Use the Euclidean recurrence, independently of the quotient in the primary check.
    a = 1
    for _ in range(e):
        a = a * p + 1
    w, r = v3(a)
    unit = r % 120
    # (-30/r) is periodic modulo 120 on the units. The positive residue classes
    # are computed once using the ordinary Jacobi algorithm in read_minima.
    return a, w, unit


def read_minima(file):
    jac = run_path(str(here.parent.parent / "norm" / "verify.py"))["jacobi"]
    good = {u for u in range(1, 120, 2) if gcd(u, 30) == 1 and jac(-30, u) == 1}
    result = {}
    for row in file.read_text().splitlines():
        p, e = map(int, row.split())
        assert 2 <= e <= 30 and e % 2 == 0
        assert (p == 109 or 135 < p <= 2000) and all(
            p % j for j in range(2, isqrt(p) + 1)
        )
        for f in range(2, e, 2):
            s, w, u = geometry(p, f)
            assert w > 3 or gcd(s, 5 * forbidden) > 1 or u not in good
        result[p] = e
    assert set(result) == {
        p
        for p in range(109, 2001, 2)
        if (p == 109 or p > 135) and all(p % j for j in range(2, isqrt(p) + 1))
    }
    result[3] = 4
    result[7] = 10
    return result, good


def main(file, minsfile):
    minima, good = read_minima(minsfile)
    counts = Counter()
    boxes = Counter()

    def hit(*args):
        (here / "ALERT-audit.json").write_text(json.dumps(args) + "\n")
        raise ArithmeticError("Independently verify the reported integer.")

    for line in file.open():
        tag, _, *tail = line.split()
        ps = (3, 7) + tuple(map(int, tail))
        assert len(ps) == 28 and all(p < q for p, q in zip(ps, ps[1:]))
        excluded = 5 * prod(ps[1:])
        es = []
        for p in ps:
            e = minima.get(p, 2)
            while e <= 70:
                s, w, u = geometry(p, e)
                if w <= 3 and u in good and gcd(s, excluded) == 1:
                    break
                e += 2
            es.append(e)
        inspect(ps, tuple(es), 135, boxes, hit)
        counts[tag] += 1
        if sum(counts.values()) % 5000 == 0:
            print(dict(counts), dict(boxes), flush=True)
    print(json.dumps(dict(supports=counts, regions=boxes["regions"]), sort_keys=True))


if __name__ == "__main__":
    if not __debug__ or list(here.glob("ALERT*")):
        raise SystemExit("Inspect alerts and enable assertions.")
    if len(sys.argv) == 2:
        m, _ = read_minima(Path(sys.argv[1]))
        print("validated", len(m) - 2, "cofactor prime minima")
    else:
        main(Path(sys.argv[1]), Path(sys.argv[2]))
