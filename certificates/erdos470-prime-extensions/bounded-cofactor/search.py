"""Signed excesses for a bounded number of cofactor primes with small positive exponents."""

from bisect import bisect_right
from collections import Counter
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json
import sys

HERE = Path(__file__).resolve().parent
api = run_path(str(HERE.parent / "signed-excess/last.py"))
POSITIVE = {
    2: (),
    5: (),
    6: (),
    14: (),
    15: (13,),
    18: (13,),
    23: (17,),
    26: (11,),
    42: (19, 37),
    45: (19, 31, 43),
    54: (31,),
    126: (103,),
    135: (109,),
}
M = 3969


def geometric(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def allowed(targets, B, V, p):
    common = gcd(2 * M * B, V)
    return tuple(
        e for e in targets if e % common == 0 and (e < 0 or p > e or p in POSITIVE[e])
    )


def next_cap(u, left, B, H, d):
    n, den = u.numerator, u.denominator

    def feasible(p):
        # The largest possible index for a prime >=p of exponent at most d.
        s = geometric(p, d)
        return n * M * B * s**left * p**left + H * den * p ** (
            d * left
        ) >= 2 * den * M * B * p ** ((d + 1) * left)

    upper = 2
    while feasible(upper):
        upper *= 2
    lower = upper // 2
    while upper - lower > 1:
        mid = (upper + lower) // 2
        if feasible(mid):
            lower = mid
        else:
            upper = mid
    return lower


def solve_full(B, V, targets):
    C = 21 * V - 24 * B
    if C <= 0:
        return
    Fmax = 21 * V * V - C * (V - 12 * max(targets))
    for Y in api["powers"](7, (3 * V + Fmax) // C):
        denom = C * Y - 3 * V
        if denom <= 0:
            continue
        for E in targets:
            X, rest = divmod(7 * V * Y - V + 12 * E, denom)
            if rest or X < 81:
                continue
            t = X
            while t % 3 == 0:
                t //= 3
            if t == 1:
                yield X, Y, E


def solve_last(P, S, last, targets, max_exponent):
    delta = 2 * P - S
    assert delta > 0
    for E in targets:
        q, rest = divmod(S - E, delta)
        if not rest and q > last and api["is_prime"](q):
            yield q, 1, E
        if max_exponent == 1:
            continue
        # For q>|E|, any repeated solution has 0<K<delta. Other q are finite.
        possible = [q for q in range(last + 2, abs(E) + 1, 2) if api["is_prime"](q)]
        q = 2 * P // delta
        if q > max(abs(E), last) and q * delta != 2 * P:
            possible.append(q)
        for q in possible:
            K = 2 * P - delta * q
            if not K or (delta + E) % K:
                continue
            Q = 1 + (q - 1) * ((delta + E) // K)
            if Q < q * q:
                continue
            power = q * q
            for e in range(2, max_exponent + 1):
                if Q == power and api["is_prime"](q):
                    yield q, e, E
                if power >= Q:
                    break
                power *= q


def terminal_slices(B, V, last, targets, cap, qbound=None):
    if qbound is None:
        halves = api["fixed_halves"](B, V)
    else:
        # For each q^e in range, the nonzero integer 21 V sigma(q^e)-24 B q^e
        # and the seed equation bound min(3^a,7^b) uniformly.
        seed_cap = 10 * V * geometric(qbound, cap) + 12 * max(abs(E) for E in targets)
        halves = (
            (t, x, z, B * x, (t * x - 1) // (t - 1) * V)
            for t, z in ((3, 7), (7, 3))
            for x in api["powers"](t, seed_cap)
        )
    for fixed, x, t, h, s in halves:
        D = t * s - 2 * (t - 1) * h
        if D > 0:
            zmax = (s - 1) // D
        else:
            assert D < 0 and s * (last + 1) > (t - 1) * max(0, -min(targets))
            qmax = 1 + (t * s - 1) // (-D)
            if qbound is not None:
                qmax = min(qmax, qbound)
            if qmax <= last:
                continue
            zmax = s * geometric(qmax, cap) + (t - 1) * max(targets)
        for z in api["powers"](t, zmax):
            P = h * z
            S = s * ((t * z - 1) // (t - 1))
            for q, e, E in solve_last(P, S, last, targets, cap):
                if (qbound is None or q <= qbound) and allowed(
                    (E,), B * q**e, V * geometric(q, e), q
                ):
                    X, Y = (x, z) if fixed == 3 else (z, x)
                    yield X, Y, q, e, E


def search(k, table):
    counts = Counter()
    negatives = set()
    targets = (
        tuple(POSITIVE) + tuple(range(1 - 9 * (5 - k), 0)) if k < 5 else tuple(POSITIVE)
    )

    def accept(factors, X, Y, E):
        B = prod(p**e for p, e in factors)
        V = prod(geometric(p, e) for p, e in factors)
        N = X * Y * B
        S = (3 * X - 1) // 2 * ((7 * Y - 1) // 6) * V
        assert S - 2 * N == E and all(api["is_prime"](p) for p, _ in factors)
        if E > 0:
            (HERE / "ALERT-primary.json").write_text(
                json.dumps(
                    dict(
                        N=str(N), sigma=str(S), E=E, X=str(X), Y=str(Y), factors=factors
                    )
                )
                + "\n"
            )
            raise ArithmeticError("Verify the candidate independently.")
        negatives.add((factors, X, Y, E))

    def visit(factors, B, V, left, active):
        last = factors[-1][0] if factors else 7
        prefix_squared = any(e == 2 for _, e in factors)
        available = 1 if k == 5 and left > 1 and prefix_squared else 2
        counts["prefixes"] += 1
        u = api["index"](B, V)
        if not u:
            return
        if left == 1 and 7 * V > 8 * B:
            counts["critical_prefixes"] += 1
            for X, Y, p, e, E in terminal_slices(B, V, last, active, available):
                accept(factors + ((p, e),), X, Y, E)
            return
        limit = next_cap(u, left, B, max(0, -min(active)), 2)
        if left == 1 and limit > 250000:
            counts["large_subcritical_prefixes"] += 1
            for X, Y, p, e, E in terminal_slices(B, V, last, active, available, limit):
                accept(factors + ((p, e),), X, Y, E)
            return
        if limit > table[-1]:
            raise ArithmeticError(("extend prime table", k, factors, left, limit))
        for i in range(bisect_right(table, last), bisect_right(table, limit)):
            p = table[i]
            for e in range(1, available + 1):
                b = B * p**e
                v = V * geometric(p, e)
                keep = allowed(active, b, v, p)
                if not keep:
                    continue
                fs = factors + ((p, e),)
                if left > 1:
                    visit(fs, b, v, left - 1, keep)
                else:
                    counts["full_supports"] += 1
                    for X, Y, E in solve_full(b, v, keep):
                        accept(fs, X, Y, E)

    visit((), 1, 1, k, targets)
    return dict(
        rank=k,
        exponent_limit=2,
        squares_before_last=(1 if k == 5 else k - 1),
        counts=dict(counts),
        negative=sorted(negatives),
    )


if __name__ == "__main__":
    if not __debug__ or list(HERE.glob("ALERT*")):
        raise SystemExit("Review alerts and enable assertions.")
    assert (7, 2, 36) in set(solve_last(45, 78, 5, (36,), 2))
    assert (7, 1, -6) in set(solve_last(45, 78, 5, (-6,), 2))
    ranks = list(map(int, sys.argv[1:])) or list(range(1, 6))
    assert all(1 <= r <= 5 for r in ranks)
    table = api["primes"](2100000)
    for k in ranks:
        print(json.dumps(search(k, table), sort_keys=True), flush=True)
