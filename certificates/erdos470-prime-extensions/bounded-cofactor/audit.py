"""Enumerate exponent patterns separately and use discriminants for repeated final primes."""

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import json, sys

HERE = Path(__file__).resolve().parent
base = run_path(str(HERE.parent / "signed-excess/independent.py"))
M = 3969


@lru_cache(None)
def missing(p):
    weights = {
        3**a * 7**b * j
        for a in range(5)
        for b in range(3)
        for j in ((1, p) if p else (1,))
        if 3**a * 7**b * j <= 135
    }
    bits = 1
    for d in sorted(weights):
        bits |= bits << d
    return frozenset(e for e in range(1, 136) if not (bits >> e) & 1)


def geometric_period(p, mod, initial):
    v = sum(p**j for j in range(initial + 1)) % mod
    seen = set()
    while v not in seen:
        seen.add(v)
        v = (p * v + 1) % mod
    assert v == sum(p**j for j in range(initial + 1)) % mod
    return seen


def seed_residues(mod, constant, var, first):
    sums = geometric_period(var, mod, first)
    return [frozenset(v * constant * s % mod for s in sums) for v in range(mod)]


mod81 = seed_residues(81, 121, 7, 2)
mod49 = seed_residues(49, 57, 3, 4)


def keep(es, B, V, p):
    g = gcd(M * B, V)
    return tuple(e for e in es if e % g == 0 and (e < 0 or p > 135 or e in missing(p)))


def last_power(P, S, last, e, E):
    delta = 2 * P - S
    if e == 1:
        q, rest = divmod(S - E, delta)
    else:
        assert e == 2 and S > E
        discriminant = S * S + 4 * delta * (S - E)
        r = isqrt(discriminant)
        if r * r != discriminant:
            return
        q, rest = divmod(r + S, 2 * delta)
    if not rest and q > last and base["prime"](q):
        return q


def high(B, V, last, e, targets, q_bound):
    H = max(abs(t) for t in targets)
    if 7 * V > 8 * B:
        rows = base["slices"](B, V)
    else:
        assert q_bound
        sup = V * (e + 1) * q_bound**e
        # At least one of the two seed powers lies in the indicated finite strip.
        rows = (
            (p, x, t, B * x, V * base["geometric"](p, x))
            for p, t, scale in ((3, 7, 21), (7, 3, 9))
            for x in base["exponents"](p, scale * (sup + H))
        )
    for p, x, t, h, s in rows:
        D = t * s - 2 * h * (t - 1)
        if D > 0:
            top = (s - 1) // D
        else:
            assert D and s * (last + 1) > (t - 1) * H
            # A single remaining prime and its limiting index give this bound from the deficiency.
            qlimit = (2 * h + H) * (t - 1) // (-D)
            if q_bound is not None:
                qlimit = min(qlimit, q_bound)
            if qlimit <= last:
                continue
            top = (e + 1) * s * qlimit**e + (t - 1) * H
        for y in base["exponents"](t, top):
            P = h * y
            S = s * base["geometric"](t, y)
            assert 2 * P > S
            for E in targets:
                q = last_power(P, S, last, e, E)
                if (
                    q
                    and (q_bound is None or q <= q_bound)
                    and keep((E,), B * q**e, V * ((q ** (e + 1) - 1) // (q - 1)), q)
                ):
                    X, Y = (x, y) if p == 3 else (y, x)
                    yield X, Y, q, E


def run(k, table):
    targets = tuple(sorted(missing(0))) + tuple(-i for i in range(1, 9 * (5 - k)))
    counts = Counter()
    hits = set()

    def accept(fs, X, Y, E):
        N = X * Y * prod(p**e for p, e in fs)
        S = (
            base["geometric"](3, X)
            * base["geometric"](7, Y)
            * prod(base["geometric"](p, p**e) for p, e in fs)
        )
        assert S - 2 * N == E and all(base["prime"](p) for p, e in fs)
        if E > 0:
            (HERE / "ALERT-independent.json").write_text(
                json.dumps(
                    dict(N=str(N), sigma=str(S), factors=fs, X=str(X), Y=str(Y), E=E)
                )
                + "\n"
            )
            raise ArithmeticError("Check the positive candidate.")
        hits.add((fs, X, Y, E))

    def visit(fs, B, V, exps, es):
        last = fs[-1][0] if fs else 7
        n, d = base["ceiling_index"](B, V)
        if not n:
            return
        counts["prefixes"] += 1
        r = len(exps)
        e = exps[0]
        H = max(0, -min(es))
        # Bernoulli gives 2p-2r <= (n/d)p+H/(M B).
        limit = (2 * r * d * M * B + d * H) // ((2 * d - n) * M * B)
        if r == 1 and (7 * V > 8 * B or limit > 130000):
            counts["terminal_slices"] += 1
            for X, Y, q, E in high(B, V, last, e, es, None if 7 * V > 8 * B else limit):
                accept(fs + ((q, e),), X, Y, E)
            return
        if limit > table[-1]:
            raise ArithmeticError(("extend sieve", fs, limit))
        for i in range(bisect_right(table, last), bisect_right(table, limit)):
            p = table[i]
            # Use the geometric sum at the prescribed exponent of each remaining prime.
            mult = prod(base["geometric"](p, p**f) for f in exps)
            qprod = p ** sum(exps)
            if n * mult * M * B * p**r + H * d * qprod < 2 * d * M * B * qprod * p**r:
                break
            b = B * p**e
            v = V * base["geometric"](p, p**e)
            factors = fs + ((p, e),)
            cand = keep(es, b, v, p)
            if not cand:
                continue
            if r > 1:
                visit(factors, b, v, exps[1:], cand)
            else:
                valid = [
                    E
                    for E in cand
                    if E % 81 in mod81[v % 81] and E % 49 in mod49[v % 49]
                ]
                if not valid:
                    continue
                counts["support_axes"] += 1
                for X, Y, E in base["solve_axes"](b, v, valid):
                    accept(factors, X, Y, E)

    for exps in product((1, 2), repeat=k):
        if k < 5 or exps[:-1].count(2) <= 1:
            visit((), 1, 1, exps, targets)
    print(
        json.dumps(
            dict(
                rank=k,
                squares_before_last=(1 if k == 5 else k - 1),
                counts=counts,
                negative=sorted(hits),
            ),
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__ or list(HERE.glob("ALERT*")):
        raise SystemExit("Inspect alerts and enable assertions.")
    base["self_test"]()
    assert last_power(45, 78, 5, 2, 36) == 7 and last_power(45, 78, 5, 1, -6) == 7
    assert (2, 5, 6, 14, 15, 18, 23, 26, 42, 45, 54, 126, 135) == tuple(
        sorted(missing(0))
    )
    for a, b in product(range(4, 34), range(2, 65)):
        s = base["geometric"](3, 3**a) * base["geometric"](7, 7**b)
        assert s % 81 in mod81[1] and s % 49 in mod49[1]
    table = base["make_sieve"](2500000)
    ranks = list(map(int, sys.argv[1:])) or list(range(1, 6))
    assert all(1 <= k <= 5 for k in ranks)
    for k in ranks:
        run(k, table)
