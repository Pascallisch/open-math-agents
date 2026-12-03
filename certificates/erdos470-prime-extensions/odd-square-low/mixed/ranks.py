"""Bound the total cofactor rank when at most h of its exponents can exceed two."""

from math import isqrt
from pathlib import Path
import json, sys


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def run(path):
    Q = 2**160
    high = [p for p in range(109, 199) if (p == 109 or p > 135) and prime(p)]
    sq = [[], []]
    with path.open() as f:
        for row in f:
            p, mask = map(int, row.split())
            if mask & 2 and (p == 109 or p > 135):
                sq[int(p % 3 == 1)].append(p)
    special = sq[1][:3]
    ordinary = sq[0]
    assert special == [199, 211, 241] and ordinary[0] == 251 and high[-1] == 197
    assert len(ordinary) == 412563

    def mul(pair, n, d):
        l, u = pair
        return l * n // d, (u * n + d - 1) // d

    base = (7 * Q // 4, 7 * Q // 4)
    for p in special:
        base = mul(base, p * p + p + 1, p * p)
    for h in range(len(high) + 1):
        if h:
            p = high[h - 1]
            base = mul(base, p, p - 1)
        l, u = base
        assert u < 2 * Q
        for j, p in enumerate(ordinary, 1):
            l, u = mul((l, u), p * p + p + 1, p * p)
            if l > 2 * Q:
                print(json.dumps(dict(h=h, k=h + 3 + j, ordinary=j, last=p)))
                break
            assert u < 2 * Q
        else:
            b = 99999995
            extra = b * ((2 * Q) ** 6 - u**6) // (6 * u**6)
            assert (b + 6 * extra) * u**6 <= b * (2 * Q) ** 6
            print(
                json.dumps(
                    dict(
                        h=h,
                        k=h + 3 + len(ordinary) + extra + 1,
                        ordinary=len(ordinary),
                        extra=extra,
                    )
                )
            )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run(Path(sys.argv[1]))
