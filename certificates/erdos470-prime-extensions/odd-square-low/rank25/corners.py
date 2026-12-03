"""Split the even exponent ranges on every possible 25-prime cofactor at excess 135."""

from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate
from math import isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent
E = 135


def primality(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


pool = [p for p in range(109, 572, 2) if (p == 109 or p > 135) and primality(p)]
A = [1, *accumulate(pool, lambda a, b: a * b)]
B = [1, *accumulate([p - 1 for p in pool], lambda a, b: a * b)]


@lru_cache(None)
def geom(p, e):
    x = p**e
    return x, (p * x - 1) // (p - 1)


def boxes(ps, es, target, counters, on_hit):
    n = prod(p**e for p, e in zip(ps, es))
    sig = prod(geom(p, e)[1] for p, e in zip(ps, es))

    def visit(free, lo, N, S, M, V):
        counters["boxes"] += 1
        if M <= 2 * V:
            counters["upper_deficient"] += 1
            return
        excess = S - 2 * N
        if excess >= 0:
            counters["lower_nondeficient"] += 1
            if excess == target:
                on_hit(ps, lo, N, S)
            if excess < target:
                assert all(
                    (ps[i] + 1) * (S // geom(ps[i], lo[i])[1]) + ps[i] ** 2 * excess
                    > target
                    for i in free
                )
            return
        assert free
        i = min(free, key=lambda j: ps[j] ** (lo[j] + 1))
        p, e = ps[i], lo[i]
        x, s = geom(p, e)
        rest = tuple(j for j in free if j != i)
        visit(rest, lo, N, S, M // p * s, V // (p - 1) * x)
        raised = list(lo)
        raised[i] += 2
        visit(free, tuple(raised), N * p * p, S // s * geom(p, e + 2)[1], M, V)

    visit(tuple(range(len(ps))), tuple(es), n, sig, prod(ps), prod(p - 1 for p in ps))


def run():
    counts = Counter()
    digest = sha256()

    def hit(ps, es, n, s):
        (root / "ALERT.json").write_text(
            json.dumps(dict(ps=ps, es=es, n=str(n), sigma=str(s))) + "\n"
        )
        raise ArithmeticError("Verify this exact odd-square candidate.")

    def support(start, k, m, s, chosen):
        if k == 0:
            assert 7 * m > 8 * s
            counts["supports"] += 1
            digest.update((" ".join(map(str, chosen)) + "\n").encode())
            ps = (3, 7) + chosen
            es = (4, 2) + tuple(4 if p % 7 in (2, 4) else 2 for p in chosen)
            boxes(ps, es, 135, counts, hit)
            return
        for i in range(start, len(pool) - k + 1):
            if 7 * m * A[i + k] * B[i] <= 8 * s * B[i + k] * A[i]:
                break
            support(i + 1, k - 1, m * pool[i], s * (pool[i] - 1), chosen + (pool[i],))

    control = []
    boxes((3, 5, 7), (4, 2, 2), 15357, Counter(), lambda p, e, n, s: control.append(n))
    assert 99225 in control
    support(0, 25, 1, 1, ())
    print(dict(counts), "ordered support digest", digest.hexdigest())


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT.json").exists():
        raise SystemExit("Check candidate alerts and assertions.")
    run()
