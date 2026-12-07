"""Exact sorted-prefix gaps for the sharp fresh-prime extension law."""
from math import isqrt


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(small) | {n//d for d in small})


def gap(ds):
    total = 0
    bound = 0
    for d in ds:
        bound = max(d-total, bound)
        total += d
    return bound


tests = 0
for m in range(1, 400):
    ds = divisors(m)
    s, g = sum(ds), gap(ds)
    for p in (2, 3, 5, 7, 11, 13, 17, 29, 101):
        if m % p == 0:
            continue
        rows = ds.copy()
        for a in range(1, 6):
            power = p**a
            rows.extend(power*d for d in ds)
            actual = gap(sorted(rows))
            if (p-1)*g >= s:
                assert actual == power*g-s*((power-1)//(p-1))
            assert (actual <= g) == ((p-1)*g <= s)
            tests += 1
print("exact prime-height checks", tests)
print("dropping gaps", [(m, gap(divisors(m))) for m in (45,315,2205)])
print("rising gaps", [(3*11**a, gap(divisors(3*11**a))) for a in range(4)])
