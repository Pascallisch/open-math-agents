"""Independent fixed-core generation and the original two-event rational cutoff."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod
import sys


@lru_cache(None)
def prime(n):
    return n >= 3 and n % 2 != 0 and all(n % j for j in range(3, isqrt(n) + 1, 2))


def sigma(p, e):
    return sum(p**i for i in range(e + 1))


def check(rows, n, total, counts):
    c = 5 * len(rows)
    target = Fraction(total, n)
    l = prod(min(4, e + 1) for p, e in rows)
    steps = sorted(
        (time, p, action)
        for p, e in rows
        for time, action in (
            [(p, "exact")] if e <= 3 else [(p, "limit"), (p ** (e + 1), "finish")]
        )
    )
    state = {p: "unstarted" for p, e in rows}
    weight = 1
    for time, p, action in steps:
        denominators = {
            q: (q**e if state[q] == "exact" else q - 1 if state[q] == "limit" else 1)
            for q, e in rows
        }
        d = prod(denominators.values())
        a = prod(
            Fraction(sigma(q, e), q**e)
            if state[q] == "exact"
            else Fraction(q, q - 1)
            if state[q] == "limit"
            else 1
            for q, e in rows
        )
        assert a != 2 and c * d <= c**weight
        if time > c * d:
            assert target - 2 >= Fraction(1, 2 * d)
            assert all(state[q] != "unstarted" and q**e < 4 * d for q, e in rows)
            w = sum(v == "limit" for v in state.values())
            assert w and (w + 1) <= 2**w and weight * 2**w == l
            assert c * n <= (c * d) ** (w + 1) <= c**l
            counts["old early stop"] += 1
            return
        e = dict(rows)[p]
        state[p] = "limit" if action == "limit" else "exact"
        weight *= e + 1 if action == "exact" else 2
    assert l == weight and c * n <= c**l
    counts["old full ordering"] += 1


def main():
    counts = Counter()
    possible = (3, 5, 7, 11, 13, 17, 19, 23)
    largest = 0
    for k in (2, 3, 4, 5):
        for bases in combinations(possible, k):
            for exponents in product((1, 2, 4, 7), repeat=k):
                core = tuple(zip(bases, exponents))
                m = prod(p**e for p, e in core)
                s = prod(sigma(p, e) for p, e in core)
                if 2 * m <= s:
                    continue
                # A fresh prime can make the product nondeficient only below this ceiling.
                limit = min(s // (2 * m - s), 5_000_000)
                if limit <= bases[-1]:
                    continue
                choices = [
                    q
                    for q in range(max(bases[-1] + 1, limit - 160), limit + 1)
                    if prime(q)
                ]
                for q in choices[-3:]:
                    n, total = m * q, s * (q + 1)
                    rows = core + ((q, 1),)
                    assert total >= 2 * n
                    if any(
                        total // sigma(p, e) * sigma(p, e - 1) >= 2 * (n // p)
                        for p, e in rows
                    ):
                        continue
                    counts["primitive completions"] += 1
                    check(rows, n, total, counts)
                    largest = max(largest, n)
    assert counts["primitive completions"] > 50
    print("independent fixed-core checks", dict(counts), "largest", largest)
    sys.set_int_max_str_digits(0)
    for k in (6, 7, 8):
        c = 5 * k
        squarefree = c ** (2**k - 1)
        general = c ** (4**k - 1)
        print(
            "k",
            k,
            "digits in the squarefree and general cutoffs",
            len(str(squarefree)),
            len(str(general)),
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
