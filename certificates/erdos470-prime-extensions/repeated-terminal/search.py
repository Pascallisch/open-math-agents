"""Test the remaining low excesses with multiplicity at least two on the largest cofactor prime."""

from bisect import bisect_right
from collections import Counter
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
shared = root.parent / "signed-excess" / "last.py"
api = run_path(str(shared))
goals = tuple(api["rows"])
primes = api["primes"]
powers = api["powers"]
is_prime = api["is_prime"]
index = api["index"]
fixed_halves = api["fixed_halves"]


def geometric(base, power):
    return (base * power - 1) // (base - 1)


def all_powers(base, minimum, maximum):
    power = base**minimum
    while power <= maximum:
        yield power
        power *= base


def pure(power, base, minimum):
    if power < base**minimum:
        return False
    while power % base == 0:
        power //= base
    return power == 1


def compatible(es, B, V, p):
    g = gcd(7938 * B, V)
    return tuple(e for e in es if e % g == 0 and (p > e or p in api["rows"][e]))


def two_powers(h, S, first, second, es):
    r, low_r = first
    s, low_s = second
    A = (r - 1) * (s - 1)
    C = r * s * S - 2 * h * A
    if C <= 0:
        return
    for e in es:
        F = r * s * S * S - C * (S - A * e)
        for X in all_powers(r, low_r, (s * S + F) // C):
            d = C * X - s * S
            if d <= 0 or F % d:
                continue
            Y, rem = divmod(F // d + r * S, C)
            if rem == 0 and pure(Y, s, low_s):
                yield X, Y, e


def full_support(B, V, q, es):
    if 7 * V * q <= 8 * B * (q - 1):
        return
    base = (3, 7, q)
    minimum = (4, 2, 2)
    j = 4
    while True:
        h = B * prod(p**j for p in base)
        S = V * prod(geometric(p, p**j) for p in base)
        if S - 2 * h > max(es):
            break
        j += 1
    for i, p in enumerate(base):
        left, right = (i + 1) % 3, (i + 2) % 3
        for v in all_powers(p, minimum[i], p ** (j - 1)):
            h = B * v
            S = V * geometric(p, v)
            for X, Y, e in two_powers(
                h, S, (base[left], minimum[left]), (base[right], minimum[right]), es
            ):
                row = [0, 0, 0]
                row[i], row[left], row[right] = v, X, Y
                yield (row[0], row[1], row[2], e)


def tail_powers(P, S, q, es):
    delta = 2 * P - S
    K = 2 * P - delta * q
    if K <= 0:
        return
    for e in es:
        G, rem = divmod(delta + e, K)
        if rem or G < q + 1:
            continue
        # If K divides, 1+q+...+q^(c-1)=G is equivalent to q^c=(q-1)G+1.
        Q = (q - 1) * G + 1
        if pure(Q, q, 2):
            yield Q, e


def critical(B, V, last, es, table, ct):
    for fixed, x, t, h, s in fixed_halves(B, V):
        D = t * s - 2 * (t - 1) * h
        if D > 0:
            limit = (s - 1) // D
        else:
            assert D < 0
            qmax = (2 * (t - 1) * h - 1) // (-D)
            if qmax <= last:
                continue
            limit = qmax * (2 * t * s * s + 2 * (t - 1) * max(es) + 2 * s)
        for z in powers(t, limit):
            P = h * z
            S = s * geometric(t, z)
            delta = 2 * P - S
            assert delta > 0
            cap = max(es) // delta
            candidates = list(
                table[bisect_right(table, last) : bisect_right(table, cap)]
            )
            q = 2 * P // delta
            if q > max(last, cap) and 2 * P % delta != 0:
                candidates.append(q)
            for q in candidates:
                allowed = compatible(es, B * q, V, q)
                if not allowed:
                    continue
                ct["geometric_tests"] += len(allowed)
                for Q, e in tail_powers(P, S, q, allowed):
                    if is_prime(q):
                        X, Y = (x, z) if fixed == 3 else (z, x)
                        yield X, Y, q, Q, e


def next_bound(u, r):
    n, d = u.numerator, u.denominator
    if r == 1:
        return (2 * d - 1) // (2 * d - n)

    def possible(p):
        return n * p**r > 2 * d * (p - 1) ** r

    hi = 2
    while possible(hi):
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if possible(mid):
            lo = mid
        else:
            hi = mid
    return lo


def main(k, table):
    ct = Counter()

    def report(fs, X, Y, q, Q, e):
        n = X * Y * prod(fs) * Q
        s = (
            geometric(3, X)
            * geometric(7, Y)
            * prod(p + 1 for p in fs)
            * geometric(q, Q)
        )
        assert s == 2 * n + e and is_prime(q)
        row = dict(
            smaller=fs,
            X=str(X),
            Y=str(Y),
            q=str(q),
            Q=str(Q),
            excess=e,
            n=str(n),
            sigma=str(s),
        )
        (root / "ALERT.json").write_text(json.dumps(row) + "\n")
        raise ArithmeticError("Check this possible witness independently.")

    def visit(fs, B, V, left, es):
        last = fs[-1] if fs else 7
        ct["prefixes"] += 1
        u = index(B, V)
        if not u:
            return
        if left == 1 and 7 * V > 8 * B:
            ct["critical"] += 1
            for X, Y, q, Q, e in critical(B, V, last, es, table, ct):
                report(fs, X, Y, q, Q, e)
            return
        limit = next_bound(u, left)
        assert limit <= table[-1], (fs, limit)
        for i in range(bisect_right(table, last), bisect_right(table, limit)):
            p = table[i]
            v = V if left == 1 else V * (p + 1)
            allowed = compatible(es, B * p, v, p)
            if not allowed:
                continue
            if left > 1:
                visit(fs + (p,), B * p, v, left - 1, allowed)
            else:
                ct["full_supports"] += 1
                for X, Y, Q, e in full_support(B, V, p, allowed):
                    report(fs, X, Y, p, Q, e)

    visit((), 1, 1, k, goals)
    print(k, dict(ct), "zero low-gap solutions", flush=True)


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT.json").exists():
        raise SystemExit("Check the alert and assertions.")
    assert (49, 36) in tail_powers(45, 78, 7, (36,))
    x, y, q, Q = 81, 49, 23, 529
    B, V = 209, 240
    P = x * y * B
    S = geometric(3, x) * geometric(7, y) * V
    e = S * geometric(q, Q) - 2 * P * Q
    assert e > 0 and (Q, e) in tail_powers(P, S, q, (e,))
    assert (x, y, Q, e) in full_support(B, V, q, (e,))
    table = primes(2200000)
    for k in range(1, 6):
        main(k, table)
