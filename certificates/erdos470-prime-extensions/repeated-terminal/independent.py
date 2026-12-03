"""Monotone exponent boxes and a short interval for the repeated terminal prime."""

from bisect import bisect_right
from collections import Counter
from itertools import count
from math import prod
from pathlib import Path
from runpy import run_path
import json

root = Path(__file__).resolve().parent
shared = root.parent / "signed-excess" / "independent.py"
old = run_path(str(shared))
G = old["geometric"]
prime = old["prime"]
es0 = old["SMALL"]
counts = Counter()


def boxes(h, s, variables, targets):
    """Enumerate every positive-target solution on this fixed prime support."""
    if len(variables) == 1:
        p, start = variables[0]
        den = p * s - 2 * (p - 1) * h
        if den > 0:
            for e in targets:
                z, rem = divmod(s + (p - 1) * e, den)
                if rem == 0 and z >= p**start:
                    k = 0
                    while z % p == 0:
                        z //= p
                        k += 1
                    if z == 1:
                        yield {p: k}, e
        return
    limiting_num = s * prod(p for p, a in variables)
    limiting_den = h * prod(p - 1 for p, a in variables)
    if limiting_num <= 2 * limiting_den:
        return
    for extra in count(0):
        n = h
        sigma = s
        for p, base in variables:
            x = p ** (base + extra)
            n *= x
            sigma *= G(p, x)
        if sigma - 2 * n > max(targets):
            break
    # Partition by the first coordinate lying below its diagonal threshold.
    for i, (p, base) in enumerate(variables):
        other = tuple(
            (v, lo + extra if pos < i else lo)
            for pos, (v, lo) in enumerate(variables)
            if pos != i
        )
        x = p**base
        for exponent in range(base, base + extra):
            for values, e in boxes(h * x, s * G(p, x), other, targets):
                yield {**values, p: exponent}, e
            x *= p


def recurrence(P, S, q, es):
    delta = 2 * P - S
    K = 2 * P - delta * q
    if K <= 0:
        return
    power = q
    excess = S - delta * q
    while excess <= max(es):
        if power > q and excess in es:
            yield power, excess
        power *= q
        excess = q * excess + S


def limited(P, S, last, es):
    delta = 2 * P - S
    assert delta > 0
    W = (delta + max(es)) // (last + 2)
    # K=2P-delta*q is at least one and at most W when the exponent is >=2.
    lo = max(last + 1, (2 * P - W + delta - 1) // delta)
    hi = (2 * P - 1) // delta
    for q in range(lo, hi + 1):
        if q % 2 == 0:
            continue
        for power, e in recurrence(P, S, q, es):
            if prime(q):
                yield q, power, e


def critical(B, V, last, es, table):
    for fixed, x, t, h, s in old["slices"](B, V):
        D = t * s - 2 * (t - 1) * h
        if D > 0:
            upper = (s - 1) // D
        else:
            assert D < 0
            pmax = (2 * (t - 1) * h - 1) // (-D)
            if pmax <= last:
                continue
            if pmax <= 512:
                counts["small_prime_slices"] += 1
                for q in table[bisect_right(table, last) : bisect_right(table, pmax)]:
                    for powers, e in boxes(h, s, ((t, 4 if t == 3 else 2), (q, 2)), es):
                        z = t ** powers[t]
                        X, Y = (x, z) if fixed == 3 else (z, x)
                        yield X, Y, q, q ** powers[q], e
                continue
            upper = pmax * (2 * t * s * s + (s + 1) * (t - 1) * max(es) + 2 * s)
        for z in old["exponents"](t, upper):
            P = h * z
            S = s * G(t, z)
            counts["fixed_prefixes"] += 1
            for q, Q, e in limited(P, S, last, es):
                X, Y = (x, z) if fixed == 3 else (z, x)
                yield X, Y, q, Q, e


def run(k, table):
    counts.clear()

    def report(fs, x, y, q, Q, e):
        if e not in old["possible"]((e,), prod(fs) * q, prod(p + 1 for p in fs), q):
            return
        n = prod(fs) * x * y * Q
        sigma = prod(p + 1 for p in fs) * G(3, x) * G(7, y) * G(q, Q)
        assert sigma == 2 * n + e and prime(q)
        (root / "ALERT-independent.json").write_text(
            json.dumps(
                dict(
                    smaller=fs,
                    x=str(x),
                    y=str(y),
                    q=str(q),
                    Q=str(Q),
                    n=str(n),
                    sigma=str(sigma),
                    excess=e,
                )
            )
            + "\n"
        )
        raise ArithmeticError("Independently inspect the witness candidate.")

    def walk(fs, B, V, left, es):
        last = fs[-1] if fs else 7
        counts["prefixes"] += 1
        n, d = old["ceiling_index"](B, V)
        if n == 0:
            return
        if left == 1 and 7 * V > 8 * B:
            counts["crossing_prefixes"] += 1
            for x, y, q, Q, e in critical(B, V, last, es, table):
                report(fs, x, y, q, Q, e)
            return
        # Bernoulli gives (1-1/p)^left >= 1-left/p.
        limit = (2 * left * d - 1) // (2 * d - n)
        assert limit <= table[-1]
        for i in range(bisect_right(table, last), bisect_right(table, limit)):
            p = table[i]
            if n * p**left <= 2 * d * (p - 1) ** left:
                break
            s = V * (p + 1) if left > 1 else V
            allowed = old["possible"](es, B * p, s, p)
            if not allowed:
                continue
            if left > 1:
                walk(fs + (p,), B * p, s, left - 1, allowed)
            else:
                counts["full_supports"] += 1
                for powers, e in boxes(B, V, ((3, 4), (7, 2), (p, 2)), allowed):
                    report(fs, 3 ** powers[3], 7 ** powers[7], p, p ** powers[p], e)

    walk((), 1, 1, k, es0)
    print("rank", k, "zero compatible solutions", dict(counts), flush=True)


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT-independent.json").exists():
        raise SystemExit("Check any alert and enable assertions.")
    assert (7, 49, 36) in limited(45, 78, 5, (36,))
    B, V = 209, 240
    x, y, q = 81, 49, 23
    P = x * y * B
    S = G(3, x) * G(7, y) * V
    e = S * G(q, q * q) - 2 * P * q * q
    assert e > 0 and (q, q * q, e) in limited(P, S, 19, (e,))
    assert ({3: 4, 7: 2, 23: 2}, e) in boxes(B, V, ((3, 4), (7, 2), (q, 2)), (e,))
    table = old["make_sieve"](2200000)
    for k in range(1, 6):
        run(k, table)
