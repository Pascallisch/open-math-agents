"""Largest-prime-first support enumeration and disjoint finite exponent boxes."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


@lru_cache(None)
def pair(p, e):
    n = p**e
    return n, (p * n - 1) // (p - 1)


def inspect(ps, start, E, stats, hit, record_upper=None):
    forbidden = 5 * prod(ps[1:])

    @lru_cache(None)
    def admissible(p, e, rem):
        while True:
            v, s = pair(p, e)
            if gcd(forbidden, s) == 1 and s % 3 ** (rem + 1) != 0:
                return e, v, s
            e += 2

    def walk(lower, free):
        stats["regions"] += 1
        known = frozenset(free)
        fixed = [
            pair(p, e) for i, (p, e) in enumerate(zip(ps, lower)) if i not in known
        ]
        fixed_n = prod(x for x, s in fixed)
        fixed_s = prod(s for x, s in fixed)
        rem = 3
        w = fixed_s
        while w % 3 == 0:
            rem -= 1
            w //= 3
        if rem < 0 or gcd(fixed_s, forbidden) > 1:
            return
        upper_num = fixed_s * prod(ps[i] for i in free)
        upper_den = fixed_n * prod(ps[i] - 1 for i in free)
        if upper_num <= 2 * upper_den:
            if upper_num == 2 * upper_den:
                assert not free
            elif record_upper is not None:
                record_upper(upper_num, upper_den)
            return
        low = list(lower)
        N = fixed_n
        S = fixed_s
        positive = []
        for i in free:
            e, n, s = admissible(ps[i], low[i], rem)
            low[i] = e
            N *= n
            S *= s
            if s % 3 == 0:
                positive.append((i, n, s))
        if S - 2 * N == E:
            hit(ps, tuple(low), N, S)
            return
        if S - 2 * N > E or not free:
            return
        if len(positive) > rem:
            # At least len(positive)-rem of these blocks must move to a unit divisor sum.
            ratios = []
            for i, n, s in positive:
                _, z, t = admissible(ps[i], low[i], 0)
                ratios.append(Fraction(t * n, z * s))
            adjustment = min(ratios) ** (len(positive) - rem)
            if S * adjustment.numerator > (2 * N + E) * adjustment.denominator:
                return
        high = list(low)
        changed = []
        while S - 2 * N <= E:
            i = min(free, key=lambda j: ps[j] ** (high[j] + 1))
            if i not in changed:
                changed.append(i)
            old_n, old_s = pair(ps[i], high[i])
            high[i], new_n, new_s = admissible(ps[i], high[i] + 2, rem)
            S = S // old_s * new_s
            N = N // old_n * new_n
        limits = list(low)
        for i in reversed(changed):
            rest = tuple(j for j in free if j != i)
            e = low[i]
            while e < high[i]:
                limits[i] = e
                walk(tuple(limits), rest)
                e = admissible(ps[i], e + 2, rem)[0]
            limits[i] = high[i]

    walk(tuple(start), tuple(range(len(ps))))


def main():
    primes = [p for p in range(109, 3001, 2) if (p == 109 or p > 135) and prime(p)]
    idx = lambda p: Fraction(p, p - 1)
    lim = prod(map(idx, primes[:24]), start=Fraction(7, 4))
    assert lim < 2
    cap = (2 * lim.denominator - 1) // (2 * lim.denominator - lim.numerator)
    assert cap == 571
    assert lim * 1141 * 1143 > 2 * (1141**2 - 1)
    assert lim * 1142 * 1144 <= 2 * (1142**2 - 1)
    needed = []
    for p in primes[:25]:
        best = [v for v in primes[:26] if v != p][:25]
        if prod(map(idx, best), start=Fraction(7, 4)) <= 2:
            needed.append(p)
    assert needed == primes[:9]
    rest = [p for p in primes if p <= cap and p not in needed]
    prefix_num = [prod(rest[:j]) for j in range(17)]
    prefix_den = [prod(p - 1 for p in rest[:j]) for j in range(17)]
    supports = []

    def descend(upper, count, num, den, selected):
        if count == 0:
            supports.append(tuple(needed) + tuple(reversed(selected)))
            return
        for i in range(count - 1, upper):
            q = rest[i]
            if num * q * prefix_num[count - 1] <= den * (q - 1) * prefix_den[count - 1]:
                break
            descend(i, count - 1, num * q, den * (q - 1), selected + (q,))

    descend(len(rest), 16, 7 * prod(needed), 8 * prod(p - 1 for p in needed), ())
    stats = Counter()
    digest = sha256()

    def hit(ps, es, n, s):
        (root / "ALERT-independent.json").write_text(
            json.dumps(dict(ps=ps, es=es, n=str(n), sigma=str(s))) + "\n"
        )
        raise ArithmeticError("Check the odd square candidate.")

    for support in sorted(supports):
        digest.update((" ".join(map(str, support)) + "\n").encode())
        inspect((3, 7) + support, (4, 2) + (2,) * 25, 135, stats, hit)
    print(
        "prime supports",
        len(supports),
        "regions",
        stats["regions"],
        "ordered digest",
        digest.hexdigest(),
    )


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-independent.json").exists():
        raise SystemExit("Check the alert and assertions.")
    control = []
    inspect(
        (3, 5, 7), (4, 2, 2), 15357, Counter(), lambda ps, es, n, s: control.append(n)
    )
    assert 99225 in control
    main()
