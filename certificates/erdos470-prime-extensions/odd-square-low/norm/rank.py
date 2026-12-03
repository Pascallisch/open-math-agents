"""Rigorous upper and lower bounds for extremal products of squared prime indices."""

from itertools import islice
from pathlib import Path
import json
import sys

# E, allowed cofactor prime bases at/below E, discriminant mask bit, allowable v3(b+1).
rows = (
    (5, (), 1, (0,)),
    (15, (13,), 2, (0,)),
    (23, (17,), 4, (0,)),
    (45, (19, 31, 43), 1, (0, 1, 2)),
    (135, (109,), 2, (0,)),
)


def rank(path, limit, precision):
    Q = 10**precision
    eligible = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
    assert all(11 <= p <= limit and 0 < mask < 8 for p, mask in eligible)
    assert all(x[0] < y[0] for x, y in zip(eligible, eligible[1:]))
    for E, low, bit, js in rows:
        three = 0
        e = E
        while e % 3 == 0:
            e //= 3
            three += 1
        for j in js:
            special = list(
                islice(
                    (
                        p
                        for p, mask in eligible
                        if mask & bit and p % 3 == 1 and (p > E or p in low)
                    ),
                    three - j,
                )
            )
            assert len(special) == three - j
            ordinary = (
                p
                for p, mask in eligible
                if mask & bit and p % 3 == 2 and (p > E or p in low)
            )
            lower = upper = 7 * Q // 4

            def append(p):
                nonlocal lower, upper
                n = p * p + p + 1
                d = p * p
                lower = lower * n // d
                upper = (upper * n + d - 1) // d

            for p in special:
                append(p)
            total = len(special)
            last = None
            assert upper < 2 * Q
            for p in ordinary:
                last = p
                total += 1
                append(p)
                if lower > 2 * Q:
                    print(
                        json.dumps(
                            dict(E=E, j=j, minimum=total, special=special, crosses_at=p)
                        )
                    )
                    break
                assert upper < 2 * Q
            else:
                # Every further ordinary prime is 5 modulo 6. The jth is >= B+6j.
                # (z/(z-1))^6 < z/(z-6); the resulting product telescopes.
                base = limit + 1 + (5 - (limit + 1)) % 6 - 6
                extra = base * ((2 * Q) ** 6 - upper**6) // (6 * upper**6)
                print(
                    json.dumps(
                        dict(
                            E=E,
                            j=j,
                            minimum=total + extra + 1,
                            special=special,
                            last=last,
                            used=total,
                            extra=extra,
                            upper_six=(upper * 10**6 + Q - 1) // Q,
                        )
                    )
                )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    rank(
        Path(sys.argv[1]),
        int(sys.argv[2]),
        int(sys.argv[3]) if len(sys.argv) > 3 else 60,
    )
