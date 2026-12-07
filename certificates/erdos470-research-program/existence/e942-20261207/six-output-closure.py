"""Exact infinite-tail certificate for no 631 and precisely six exceptional blocks."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, prod
from pathlib import Path
from runpy import run_path

guide = run_path(str(Path(__file__).with_name("output-suppliers.py")))
prime = guide["prime"]
root = guide["root"]
mandatory = (8191, 10111)
cut = 10**14
tail_cap = F(4, 10**15)


def possible_singleton(p):
    # Fermat failure is a certificate of compositeness. False positives are safe.
    return (p >= 943 and p not in mandatory
            and all(pow(x, p - 1, p) == 1 for x in (2, 3, 5, 7, 11)))


def smooth_menu():
    a_limit, b_limit, t_limit = 120, 22, 25
    bases = []
    for a in range(1, a_limit + 1):
        for b in range(b_limit + 1):
            p = 2**a * 79**b - 1
            if possible_singleton(p):
                bases.append(p)
    for h in (2, 12):
        for k in range(1, t_limit * h + 1):
            p = root(79**k, h)
            assert p <= 942 or (p**(h + 1) - 1) // (p - 1) != 79**k
    tail = (F(2, 2**a_limit) * F(79, 78)
            + F(2, 78 * 79**b_limit)
            + F(28, 79**t_limit) * F(79, 78))
    tail += sum(F(1, p) for p in bases if p > cut)
    assert tail < tail_cap
    return sorted(p for p in bases if p <= cut)


@cache
def block(p, h):
    return (p**(h + 1) - 1) // (p - 1)


@cache
def index(p, h):
    return F(block(p, h), p**h)


@cache
def saturation(p):
    return F(p, p - 1)


def allowed_height(p, h, forbidden):
    while gcd(block(p, h), forbidden) > 1:
        h += 1
    return h


def verify_support(bases, target, extras, extra_cap, counts):
    forbidden = 105 * 157 * prod(bases) * prod(mandatory)
    heights = tuple(allowed_height(p, 1, forbidden) for p in bases)
    qfloor = prod(mandatory) * prod(p**h for p, h in zip(bases, heights))
    shift_cap = F(157, 104 * qfloor)
    mandatory_index = prod(index(p, 1) for p in mandatory)

    def visit(j, degrees, fixed, lower, upper, initial=False):
        counts["nodes"] += 1
        if upper * extra_cap[j] <= target or lower > target + shift_cap:
            return
        if initial:
            counts["initial nonempty intervals"] += 1
        free = [i for i in range(len(bases)) if i not in fixed]
        # Saturation divided by the current index is 1 + 1/(p^(h+1)-1).
        error_denominators = {i: bases[i]**(degrees[i] + 1) - 1 for i in free}
        best = min(free, key=error_denominators.get) if free else None
        error = F(1, error_denominators[best]) if free else F(0)
        if j < len(extras) and error <= F(1, extras[j]):
            amount = index(extras[j], 1)
            counts["singleton branches"] += 1
            visit(j + 1, degrees, fixed, lower, upper)
            visit(j + 1, degrees, fixed, lower * amount, upper * amount)
            return
        if error < tail_cap / 1000:
            # This is explicitly counted as unresolved, never as a rejection.
            counts["unresolved"] += 1
            return
        counts["height branches"] += 1
        p, h = bases[best], degrees[best]
        visit(j, degrees, fixed | {best}, lower, upper * index(p, h) / saturation(p))
        higher = list(degrees)
        higher[best] = allowed_height(p, h + 1, forbidden)
        visit(j, tuple(higher), fixed, lower * index(p, higher[best]) / index(p, h), upper)

    visit(0, heights, frozenset(),
          mandatory_index * prod(index(p, h) for p, h in zip(bases, heights)),
          mandatory_index * prod(saturation(p) for p in bases), initial=True)


if __name__ == "__main__":
    extras = smooth_menu()
    extra_cap = [1 / (1 - tail_cap)] * (len(extras) + 1)
    for j in range(len(extras) - 1, -1, -1):
        extra_cap[j] = extra_cap[j + 1] * index(extras[j], 1)
    menu = [p for p in range(943, 1041) if prime(p)]
    counts = Counter()
    for six in combinations(menu, 6):
        counts["supports"] += 1
        verify_support((317,) + six, F(105, 104), extras, extra_cap, counts)
    print("six-base menu", menu)
    print("optional singleton superset through 10^14", extras)
    print("infinite remainder reciprocal cap", tail_cap)
    print("target", dict(counts), "unresolved", counts["unresolved"])
    assert counts["supports"] == 5005 and counts["unresolved"] == 0

    # Recenter on the exact shifted index of a fully factored, admissible-height
    # integer at six eligible source bases plus two optional large singletons.
    bases = (317, 947, 953, 967, 971, 977, 1009)
    forbidden = 105 * 157 * prod(bases) * prod(mandatory)
    planted = tuple(allowed_height(p, 1, forbidden) for p in bases)
    planted_factors = list(zip(bases, planted)) + [(p, 1) for p in (*mandatory, 49927, 131071)]
    q = prod(p**h for p, h in planted_factors)
    idx = prod(index(p, h) for p, h in planted_factors)
    planted_target = idx - F(157, 104 * q)
    positive = Counter()
    verify_support(bases, planted_target, extras, extra_cap, positive)
    assert positive["unresolved"] > 0
    print("planted shifted equality kept", positive["unresolved"], "boxes")
