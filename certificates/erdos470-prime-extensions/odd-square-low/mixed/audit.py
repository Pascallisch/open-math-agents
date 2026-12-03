"""Verify large-rank crossings by integer blocks and small-rank maxima by explicit class allocations."""

from functools import lru_cache
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import json, sys


def vpr(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def records(path):
    return [json.loads(s) for s in path.read_text().splitlines()]


def verify(table, largefile, smallfile):
    mask = {}
    ordinary = []
    positive = []
    with table.open() as f:
        for l in f:
            p, m = map(int, l.split())
            if p <= 10000:
                mask[p] = m
            if m & 2 and (p == 109 or p > 135):
                (ordinary if p % 3 == 2 else positive).append(p)
    assert (positive[:3], ordinary[:1]) == ([199, 211, 241], [251])
    assert len(ordinary) == 412563
    high = [p for p in range(109, 198, 2) if (p == 109 or p > 135) and vpr(p)]
    Q = 10**80

    @lru_cache(None)
    def extremal(how, number):
        xs = high[:how]
        ps = positive[:3] + ordinary[:number]
        a = 7 * prod(xs)
        b = 4 * prod(p - 1 for p in xs)
        l = Q * a // b
        u = -((-Q * a) // b)
        for j in range(0, len(ps), 256):
            block = ps[j : j + 256]
            a = prod(p * (p + 1) + 1 for p in block)
            b = prod(block) ** 2
            l = l * a // b
            u = -((-u * a) // b)
        return l, u

    large = records(largefile)
    assert [row["h"] for row in large] == list(range(15))
    assert all(e["k"] > f["k"] for e, f in zip(large, large[1:]))
    for row in large:
        h = row["h"]
        k = row["k"]
        j = row["ordinary"]
        if h:
            assert ordinary[j - 1] == row["last"] and k == h + 3 + j
            assert extremal(h, j - 1)[1] < 2 * Q < extremal(h, j)[0]
        else:
            l, u = extremal(0, j)
            z = row["extra"]
            B = 99999995
            assert k == j + z + 4 and (B + 6 * z) * u**6 <= B * (2 * Q) ** 6
    # The two assignments of prime roles have monotone factors and the saturation
    # improvement p^3/(p^3-1) decreases with p within a square-eligible class.
    other = [
        p
        for p in range(109, 10001, 2)
        if (p == 109 or p > 135) and vpr(p) and not mask.get(p, 0) & 2
    ]
    groups = [other[:37], ordinary[:37], positive[:37]]

    @lru_cache(None)
    def part(i, high, squares):
        row = groups[i][: high + squares]
        assert len(row) == high + squares
        return Fraction(
            prod(row[:high]) * prod(p * p + p + 1 for p in row[high:]),
            prod(p - 1 for p in row[:high]) * prod(row[high:]) ** 2,
        )

    def max_index(k, h):
        best = Fraction(0)
        for i in range(h + 1):
            for j in range(h - i + 1):
                m = h - i - j
                for b in range(min(3, k - h) + 1):
                    val = part(0, i, 0) * part(1, j, k - h - b) * part(2, m, b)
                    best = max(best, val)
        return best * Fraction(7, 4)

    small = records(smallfile)
    assert [row["k"] for row in small] == list(range(25, 38))
    for row in small:
        k = row["k"]
        h = row["at_least_fourth_powers"]
        assert max_index(k, h - 1) < 2 < max_index(k, h)
    print(
        "checked",
        len(large),
        "mixed rank bounds and",
        len(small),
        "small-rank thresholds",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    verify(*(Path(x) for x in sys.argv[1:]))
