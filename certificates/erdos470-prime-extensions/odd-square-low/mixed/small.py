"""Optimize the distinct prime roles for small cofactor ranks."""

from math import isqrt
from pathlib import Path
import json, sys

N = 37


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def groups(path):
    allowed = set()
    with path.open() as f:
        for l in f:
            p, mask = map(int, l.split())
            if p > 10000:
                break
            if mask & 2:
                allowed.add(p)
    rows = [[], [], []]
    for p in range(109, 10001, 2):
        if (p == 109 or p > 135) and prime(p):
            g = 0 if p not in allowed else (1 if p % 3 == 2 else 2)
            if len(rows[g]) < N:
                rows[g].append(p)
    assert all(len(row) == N for row in rows)
    return rows


def run(path):
    Q = 2**192
    vals = {(0, 0, 0): (7 * Q // 4, 7 * Q // 4)}
    for g, row in enumerate(groups(path)):
        for p in row:
            nxt = vals.copy()
            for (num, h, b), (l, u) in vals.items():
                if num == N:
                    continue
                choices = [(h + 1, b, p, p - 1)]
                if g == 1 or (g == 2 and b < 3):
                    choices.append((h, b + (g == 2), p * p + p + 1, p * p))
                for nh, nb, n, d in choices:
                    dest = (num + 1, nh, nb)
                    low, high = nxt.get(dest, (0, 0))
                    nxt[dest] = max(low, l * n // d), max(high, (u * n + d - 1) // d)
            vals = nxt
    for k in range(25, N + 1):
        for h in range(k + 1):
            l = max(
                (v[0] for (n, f, _), v in vals.items() if n == k and f == h), default=0
            )
            u = max(
                (v[1] for (n, f, _), v in vals.items() if n == k and f == h), default=0
            )
            assert u < 2 * Q or l > 2 * Q
            if l > 2 * Q:
                print(json.dumps({"k": k, "at_least_fourth_powers": h}))
                break


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run(Path(sys.argv[1]))
