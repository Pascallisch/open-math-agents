"""Search all small positive gaps and the deficient prefixes that can break spacing."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import json

root = Path(__file__).resolve().parent
rows = {
    2: (),
    6: (),
    14: (),
    18: (13,),
    26: (11,),
    42: (19, 37),
    54: (31,),
    126: (103,),
}
M0 = 3969
PRIME_TABLE_BOUND = 2000000


def primes(n):
    f = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if f[p]:
            f[p * p :: p] = bytes((n - p * p) // p + 1)
    return [q for q in range(11, n + 1, 2) if f[q]]


def powers(t, maxz):
    z = 81 if t == 3 else 49
    while z <= maxz:
        yield z
        z *= t


def fixed_halves(B, V):
    C = 21 * V - 24 * B
    assert C > 0
    for t, z, bound in ((3, 7, 14 * V // C), (7, 3, 6 * V // C)):
        for x in powers(t, bound):
            yield t, x, z, B * x, ((t * x - 1) // (t - 1)) * V


@lru_cache(maxsize=8192)
def index(B, V):
    if 6897 * V >= 7938 * B:
        return Fraction(0)
    if 7 * V < 8 * B:
        return Fraction(7 * V, 4 * B)
    best = Fraction(0)
    for _, _, z, h, s in fixed_halves(B, V):
        D = z * s - 2 * (z - 1) * h
        assert D
        if D < 0:
            best = max(best, Fraction(z * s, (z - 1) * h))
            continue
        largest = (s - 1) // D
        y = 81 if z == 3 else 49
        if y > largest:
            continue
        while z * y <= largest:
            y *= z
        best = max(best, Fraction((z * y - 1) * s, (z - 1) * y * h))
    return best


def upper(u, left, B, missing):
    n, d = u.numerator, u.denominator
    gap = 2 * d - n
    if left == 1:
        return (M0 * B * n + missing * d) // (M0 * B * gap)
    lo = 0
    hi = (2**left - 1) * n // gap + 2

    def enough(p):
        return M0 * B * n * (p + 1) ** left + missing * d >= 2 * M0 * B * d * p**left

    while enough(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if enough(mid):
            lo = mid
        else:
            hi = mid
    return lo


def allowed(targets, B, V, p):
    div = gcd(2 * M0 * B, V)
    return tuple(
        e for e in targets if e % div == 0 and (e < 0 or p > e or p in rows[e])
    )


def is_prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def save_hit(fs, X, Y, E, hits):
    v = (3 * X - 1) // 2 * ((7 * Y - 1) // 6)
    n = X * Y
    for p in fs:
        assert is_prime(p)
        n *= p
        v *= p + 1
    assert v == 2 * n + E
    record = dict(primes=fs, X=str(X), Y=str(Y), integer=str(n), sigma=str(v), excess=E)
    if E > 0:
        (root / "ALERT-positive.json").write_text(json.dumps(record) + "\n")
        raise ArithmeticError("Independently verify the positive low-gap witness.")
    hits.add((fs, X, Y, E))


def search(k, table):
    targets = tuple(rows) + tuple(range(-2, -9 * (5 - k), -2))
    # For j=k earlier primes there are at most 5-k remaining and delta <9(5-k).
    if k == 5:
        targets = tuple(rows)
    hits = set()
    ct = Counter()

    def full(fs, B, V, es):
        C = 21 * V - 24 * B
        if C <= 0:
            return
        Fmax = 21 * V * V - C * (V - 12 * max(es))
        ct["full_supports"] += 1
        for Y in powers(7, (3 * V + Fmax) // C):
            t = C * Y - 3 * V
            if t <= 0:
                continue
            for e in es:
                ct["full_divisions"] += 1
                X, rem = divmod(7 * V * Y - V + 12 * e, t)
                if rem or X < 81:
                    continue
                z = X
                while z % 3 == 0:
                    z //= 3
                if z == 1:
                    save_hit(fs, X, Y, e, hits)

    def terminal(fs, B, V, es, last):
        ct["critical_prefixes"] += 1
        for base, x, t, h, s in fixed_halves(B, V):
            D = t * s - 2 * (t - 1) * h
            assert D
            if D > 0:
                limit = (s - 1) // D
            else:
                qmax = (t * s - 1) // (-D)
                if qmax <= last:
                    continue
                limit = s * (qmax + 1) + (t - 1) * max(es)
            for z in powers(t, limit):
                prefix = h * z
                sigma = s * ((t * z - 1) // (t - 1))
                delta = 2 * prefix - sigma
                assert delta > 0
                for e in es:
                    ct["terminal_divisions"] += 1
                    q, rem = divmod(sigma - e, delta)
                    if (
                        rem
                        or q <= last
                        or e not in allowed((e,), B * q, V * (q + 1), q)
                    ):
                        continue
                    if is_prime(q):
                        X, Y = (x, z) if base == 3 else (z, x)
                        save_hit(fs + (q,), X, Y, e, hits)

    def visit(fs, B, V, left, es):
        ct["prefix_nodes"] += 1
        u = index(B, V)
        if not u:
            return
        lim = upper(u, left, B, max(0, -min(es)))
        last = fs[-1] if fs else 7
        if lim <= last:
            return
        if left == 1 and 7 * V > 8 * B:
            terminal(fs, B, V, es, last)
            return
        assert lim <= PRIME_TABLE_BOUND, (fs, lim)
        for i in range(bisect_right(table, last), bisect_right(table, lim)):
            p = table[i]
            b = B * p
            v = V * (p + 1)
            ts = allowed(es, b, v, p)
            if not ts:
                continue
            if left == 1:
                full(fs + (p,), b, v, ts)
            else:
                visit(fs + (p,), b, v, left - 1, ts)

    visit((), 1, 1, k, targets)
    print(
        "rank",
        k,
        "negative hits",
        len(hits),
        "details",
        sorted(hits),
        "counts",
        dict(ct),
        flush=True,
    )
    return hits


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-positive.json").exists():
        raise SystemExit("Check candidate alerts and enable assertions.")
    table = primes(PRIME_TABLE_BOUND)
    for k in range(1, 6):
        search(k, table)
