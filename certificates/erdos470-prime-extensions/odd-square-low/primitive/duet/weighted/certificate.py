"""Compute the gcd forced by abundance across all 584-prime supports in the stated interval."""

from collections import Counter
from fractions import Fraction
from math import comb, gcd, isqrt, prod
import json

A, B, C, K = 147665553408, 147793734935, 110881, 584
LO, HI = 665311, 1201303
Q = 2**45
J = 10**10
# Only the final integer comparisons depend on these four tilt choices.
TILTS = {2: 211521, 3: 327101, 13: 1143377, 17: 1028593}


def primes(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b"\0\0"
    for r in range(2, isqrt(limit) + 1):
        if flags[r]:
            flags[r * r :: r] = bytes((limit - r * r) // r + 1)
    return [p for p, k in enumerate(flags) if k]


def v(x, r):
    k = 0
    while x % r == 0:
        x //= r
        k += 1
    return k


def top(ps, ell, h):
    t = Fraction(Q + h, Q)
    levels = {}
    for p in ps:
        w = v(p + 1, ell)
        row = levels.setdefault(w, [])
        if len(row) < K:
            row.append(p)
    scores = [
        (Fraction(p + 1, p) / t**w, -p, w) for w, vals in levels.items() for p in vals
    ]
    scores.sort(reverse=True)
    return [(-m, w) for _, m, w in scores[:K]]


def raw(ps):
    return A * prod(p + 1 for p in ps), B * prod(ps)


def gcd_certificate(ps):
    base_factors = set()
    small = primes(isqrt(HI) + 1)
    for p in ps[:K]:
        n = p + 1
        for r in small:
            if r * r > n:
                break
            if n % r == 0:
                base_factors.add(r)
                while n % r == 0:
                    n //= r
        if n > 1:
            base_factors.add(n)
    forced = {}
    for ell in sorted(base_factors):
        avoid = [p for p in ps if (p + 1) % ell][:K]
        n, d = raw(avoid)
        if n > d:
            continue
        h = TILTS[ell]
        line = top(ps, ell, h)
        g = sum(w for _, w in line)
        n, d = raw([p for p, w in line])

        def upper(m):
            delta = m - g
            if delta >= 0:
                return n * (Q + h) ** delta <= d * Q**delta
            return n * Q ** (-delta) <= d * (Q + h) ** (-delta)

        low = 0
        high = sum(v(p + 1, ell) for p in ps[:K])
        assert upper(low) and not upper(high)
        while high > low + 1:
            mid = (low + high) // 2
            if upper(mid):
                low = mid
            else:
                high = mid
        m = low + 1
        # A nearby tilt exposes an abundant extremal set with this cost, if it exists.
        witness = None
        for shift in (0, -1, 1, -2, 2, -10, 10, -100, 100):
            hh = h + shift
            ranks = top(ps, ell, hh)
            a, b = raw([p for p, w in ranks])
            if sum(w for _, w in ranks) == m and a > b:
                witness = {"h": hh, "last": ranks[-1][0]}
                break
        forced[ell] = {
            "minimum": m,
            "h": h,
            "last": line[-1][0],
            "weight": g,
            "abundant_witness": witness,
        }
    assert set(forced) == set(TILTS)
    return sorted(base_factors), forced


def budget(ps):
    p0 = ps[K - 1]
    n, d = raw(ps[:K])
    D = ((n - d) * J - 1) // d
    cost = [J * abs(p - p0) // (min(p, p0) * (max(p, p0) + 1)) for p in ps]
    return D, Counter(w for w in cost if w <= D)


def count_bound(D, counts):
    # Logarithmic derivative of the generating polynomial after removing constant-weight choices.
    c = [0] * (D + 1)
    for w, m in counts.items():
        if not w:
            continue
        for j in range(1, D // w + 1):
            c[j * w] += w * m * (1 if j % 2 else -1)
    a = [1]
    active = [(i, z) for i, z in enumerate(c) if z]
    for k in range(1, D + 1):
        t = 0
        for i, z in active:
            if i > k:
                break
            t += z * a[k - i]
        coeff, rem = divmod(t, k)
        assert rem == 0 and coeff >= 0
        a.append(coeff)
    # p_0 is a zero-cost choice; exactly half of the relaxed subsets have even size.
    assert counts[0] > 0
    return sum(a) << (counts[0] - 1)


def band(ps):
    h = 0
    for i in range(1, K + 1):
        a, b = raw(ps[: K - i] + ps[K : K + i])
        if a <= b:
            break
        h = i
    return h, comb(2 * h, h)


def run():
    ps = [p for p in primes(HI) if p >= LO and gcd(p + 1, B) == 1]
    assert len(ps) == 21945 and all((p + 1) % C for p in ps)
    factors, forced = gcd_certificate(ps)
    G = prod(p ** row["minimum"] for p, row in forced.items())
    mod = A * G
    assert gcd(B, mod) == 1
    D, counts = budget(ps)
    hi = count_bound(D, counts)
    h, lo = band(ps)
    data = dict(
        eligible=len(ps),
        rank=K,
        base_factors=len(factors),
        forced=forced,
        modulus_bits=mod.bit_length(),
        modulus_hex=hex(mod),
        residue_hex=hex((-C * pow(B, -1, mod)) % mod),
        cost_scale=J,
        budget=D,
        zero_cost=counts[0],
        band_swaps=h,
        lower_supports=str(lo),
        upper_supports=str(hi),
        upper_bits=hi.bit_length(),
    )
    print(json.dumps(data, indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
