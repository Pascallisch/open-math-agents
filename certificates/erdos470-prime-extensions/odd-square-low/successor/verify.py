"""Check the quadratic character of every admissible prime divisor of e+1."""

from collections import defaultdict
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

here = Path(__file__).resolve().parent
jacobi = run_path(str(here.parent / "norm" / "verify.py"))["jacobi"]
units = [x for x in range(1, 120, 2) if gcd(x, 30) == 1]
bases = sorted(units + [3, 5])


def discriminant(p):
    two = {1: 2, 3: -1, 5: -2, 7: 1}[p % 8]
    three = -3 if p % 3 == 1 else 1
    five = {0: 1, 1: 5, 2: -1, 3: -1, 4: 1}[p % 5]
    return two * three * five


def geometric(p, n):
    s = 0
    for _ in range(n):
        s = (s * p + 1) % 120
    return s


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def main():
    table = defaultdict(list)
    for p in bases:
        D = discriminant(p)
        # For base 3 or 5 the geometric sums are periodic after the first term.
        for l in units:
            z = geometric(p, l)
            assert z == geometric(p, l + 120) and gcd(z, 30) == 1
            assert jacobi(-30, z) == jacobi(D, l)
            # Use an actual prime representative and Euler's criterion as an independent check.
            q = next(
                r for r in range(l if l >= 7 else l + 120, l + 3600, 120) if prime(r)
            )
            y = (p**q - 1) // (p - 1) if p != 1 else q
            assert jacobi(-30, y) == (1 if pow(D, q // 2, q) == 1 else -1)
        if p in units:
            table[D].append(p)
    for D, classes in sorted(table.items()):
        print(f"{D:3d}", *classes)
    print(
        "unit classes with a nontrivial character:",
        sum(len(t) for D, t in table.items() if D != 1),
        "of",
        len(units),
    )
    print("other bases: 3", discriminant(3), "and 5", discriminant(5))
    assert all(
        sum(jacobi(D, l) == 1 for l in units) == (32 if D == 1 else 16) for D in table
    )
    assert sum(len(t) for t in table.values()) == 32


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
