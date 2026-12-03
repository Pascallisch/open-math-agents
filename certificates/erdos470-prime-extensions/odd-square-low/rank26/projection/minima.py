"""Independently checkable obstructions to each skipped even prime exponent, at E=135."""

from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import sys

here = Path(__file__).resolve().parent
jacobi = run_path(str(here.parent.parent / "norm" / "verify.py"))["jacobi"]
small = [p for p in range(2, 20001) if all(p % j for j in range(2, isqrt(p) + 1))]
inert = [r for r in small if r > 5 and (r == 7 or pow(-30, (r - 1) // 2, r) == r - 1)]


def run(out):
    with out.open("w") as stream:
        for p in small:
            if p > 2000:
                break
            if p != 109 and p <= 135:
                continue
            for e in range(2, 30, 2):
                s = (p ** (e + 1) - 1) // (p - 1)
                if gcd(s, 35) > 1 or s % 81 == 0:
                    continue
                while s % 3 == 0:
                    s //= 3
                if jacobi(-30, s) != 1 or any(s % r == 0 for r in inert):
                    continue
                break
            else:
                e = 30
            print(p, e, file=stream)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run(Path(sys.argv[1]))
