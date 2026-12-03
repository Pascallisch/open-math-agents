"""Reconstruct every extremal product by integer cutoff comparisons; count subsets by adding one prime at a time."""

from functools import lru_cache
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json, sys

A, B, C = 147665553408, 147793734935, 110881
Q = 1 << 45
K = 584


def vp(x, r):
    i = 0
    while x % r == 0:
        x //= r
        i += 1
    return i


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def take(ps, ell, shift, threshold):
    cost = vp(threshold + 1, ell)

    @lru_cache(None)
    def ratio(e):
        return Q ** max(0, cost - e) * (Q + shift) ** max(0, e - cost), (
            Q + shift
        ) ** max(0, cost - e) * Q ** max(0, e - cost)

    selected = []
    for p in ps:
        e = vp(p + 1, ell)
        a, b = ratio(e)
        # I(p)/t^e >= I(threshold)/t^cost.
        lhs = (p + 1) * threshold * b
        rhs = (threshold + 1) * p * a
        if lhs > rhs or (lhs == rhs and p <= threshold):
            selected.append((p, e))
    assert len(selected) == K
    return selected


def over(ps):
    return A * prod(p + 1 for p in ps) > B * prod(ps)


def check(file):
    data = json.loads(file.read_text())
    base = [n for n in range(2, isqrt(1201303) + 1) if prime(n)]
    ps = [
        p
        for p in range(665311, 1201304, 2)
        if all(p % r for r in base if r * r <= p) and gcd(B, p + 1) == 1
    ]
    assert len(ps) == data["eligible"] == 21945
    # Independently obtain the prime divisors of the reference successor product.
    successor = prod(p + 1 for p in ps[:K])
    rs = {r for r in base if successor % r == 0}
    for p in ps[:K]:
        z = p + 1
        for r in base:
            if r * r > z:
                break
            while z % r == 0:
                z //= r
        if z != 1:
            rs.add(z)
    assert len(rs) == data["base_factors"] and all(prime(r) for r in rs)
    exponents = {}
    for r in rs:
        if str(r) not in data["forced"]:
            S = [p for p in ps if (p + 1) % r][:K]
            assert len(S) == K and over(S)
            continue
        rec = data["forced"][str(r)]
        m = rec["minimum"]
        h = rec["h"]
        line = take(ps, r, h, rec["last"])
        W = sum(w for _, w in line)
        assert W == rec["weight"]
        a = A * prod(p + 1 for p, w in line)
        d = B * prod(p for p, w in line)
        k = W - (m - 1)
        assert a * Q ** max(k, 0) * (Q + h) ** max(-k, 0) <= d * (Q + h) ** max(
            k, 0
        ) * Q ** max(-k, 0)
        sample = rec["abundant_witness"]
        assert sample is not None
        line = take(ps, r, sample["h"], sample["last"])
        assert sum(w for p, w in line) == m and over([p for p, w in line])
        exponents[r] = m
    mod = A * prod(r**w for r, w in exponents.items())
    R = int(data["residue_hex"], 16)
    assert (
        mod == int(data["modulus_hex"], 16) and mod.bit_length() == data["modulus_bits"]
    )
    assert gcd(B, mod) == 1 and 0 <= R < mod and (B * R + C) % mod == 0
    j = data["cost_scale"]
    d = B * prod(ps[:K])
    a = A * prod(p + 1 for p in ps[:K])
    D = data["budget"]
    assert d * D < j * (a - d) <= d * (D + 1)
    c = [0] * (D + 1)
    c[0] = 1
    pivot = ps[K - 1]
    nzero = 0
    for p in ps:
        if p < pivot:
            n, d = pivot - p, p * (pivot + 1)
        else:
            n, d = p - pivot, pivot * (p + 1)
        w = j * n // d
        if w == 0:
            nzero += 1
        elif w <= D:
            for i in range(D, w - 1, -1):
                c[i] += c[i - w]
    upper = sum(c) * 2 ** (nzero - 1)
    assert nzero == data["zero_cost"] and str(upper) == data["upper_supports"]
    assert upper.bit_length() == data["upper_bits"]
    h = data["band_swaps"]
    worst = ps[: K - h] + ps[K : K + h]
    assert (
        len(worst) == K
        and over(worst)
        and not over(ps[: K - h - 1] + ps[K : K + h + 1])
    )
    assert data["lower_supports"] == str(comb(2 * h, h))
    print(
        "eligible",
        len(ps),
        "initial prime divisors",
        len(rs),
        "exact gcd exponents",
        sorted(exponents.items()),
    )
    print(
        "modulus bits",
        mod.bit_length(),
        "support upper bits",
        upper.bit_length(),
        "lower choices",
        comb(2 * h, h),
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check(Path(sys.argv[1]))
