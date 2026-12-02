"""Independent prime-power-block replay for odd weird numbers through nine factors."""

from collections import Counter
from functools import lru_cache
from itertools import accumulate
from math import gcd, isqrt


@lru_cache(65536)
def nextprime(n):
    """First odd prime strictly greater than positive n."""
    q = n + 1 if n % 2 == 0 else n + 2
    while any(q % d == 0 for d in range(3, isqrt(q) + 1, 2)):
        q += 2
    return q


def divisors(blocks):
    ds = [1]
    for p, a in blocks:
        ds = [d * p**j for d in ds for j in range(a + 1)]
    return sorted(ds)


@lru_cache(8192)
def profile(blocks):
    """Certify a central interval from a bitset and all later divisor gaps."""
    ds = divisors(blocks)
    proper = ds[:-1]
    sums = list(accumulate(proper, initial=0))
    gap = max(d - before for d, before in zip(proper, sums))
    bits = 1
    for i, d in enumerate(proper):
        total = sums[i + 1]
        if total > 1_000_000:
            return None
        bits |= bits << d
        missing = (~bits) & ((1 << (1 + total // 2)) - 1)
        margin = max(1, missing.bit_length())
        if total >= 2 * margin and all(
            x <= before - 2 * margin + 1
            for x, before in zip(proper[i + 1 :], sums[i + 1 :])
        ):
            hits = 1
            for x in ds:
                if x >= margin:
                    break
                hits |= hits << x
            return margin, gap, hits
    return None


def cap_first(b, m, s, r):
    """Every fresh first prime through the returned inclusive cap is covered."""
    if not b:
        return 0
    G = gcd(s, 2 * m)
    if G * (s - m) < 2 * (r - 1) * m:
        return 0
    prof = profile(b)
    if prof is None:
        return 0
    L, g, hits = prof
    A = s - m - 2 * L + 1
    if any(not ((hits >> e) & 1) for e in range(G, L, G)):
        return 0
    # A separate packed list consists of the proper divisors of m times all divisors of the cofactor.
    if 2 * r * m * g <= G * A and (s - m - L) * (b[-1][0] + 1) >= s:
        return (2 * r * m - 1) // (2 * m - s)
    # Restore all proper divisors after each prime-power block using an interleaved ordering.
    if min(A, (m + A) // g) * G < 2 * (r - 1) * m or (g + 1) * A < g * m:
        return 0
    return min(A, (m + A) // g)


def fang(n, e):
    return n < 10**21 or (n < 10**28 and e < 10**14)


def terminal_check(b, m, s, low, hi, Q, nmax, emax, stats):
    """Certify all incompletely resolved final pairs or singleton primes."""
    if fang(nmax, emax):
        return
    L, g, hits = profile(b)
    width = s - m
    qmin = b[-1][0] + 1
    if low is not None:
        assert g * hi <= width - 2 * L + 1
        width *= low + 1
        qmin = low + 1
    assert g * Q <= width - 2 * L + 1
    assert emax <= (qmin + 1) * width - L
    stats["terminal intervals"] += 1
    if nmax < 10**28:
        assert L <= 10**14
        return
    D = 2 * m - s
    G = gcd(s, D)
    for e in range(G, L, G):
        if hits >> e & 1:
            continue
        stats["small-excess tests"] += 1
        if low is None:
            q, rem = divmod(s - e, D)
            assert rem or q < qmin or q > Q or m * q < 10**28
        else:
            for p in range(low, hi + 1):
                q, rem = divmod(s * (p + 1) - e, D * p - s)
                assert rem or q <= p or q > Q or m * p * q < 10**28


def search(b, m, s, r, stats):
    """Enumerate complete prime-power blocks, with r factors still to choose."""
    assert s < 2 * m
    last = b[-1][0] if b else 1
    D = 2 * m - s
    cap = cap_first(b, m, s, r)
    if cap:
        stats["certified initial intervals"] += 1
    lower = max(last, cap)
    if s * (lower + 2) ** r <= 2 * m * (lower + 1) ** r:
        return
    if r == 1:
        Q = (s - 1) // D
        if Q > lower:
            terminal_check(b, m, s, None, None, Q, m * Q, s - D * (lower + 1), stats)
        return
    # A deficient mp is necessary for any new prime p that can start this branch.
    excluded = max(lower, s // D)
    if r == 2:
        p = s // D + 1
        e = s * (p + 1) - D * p * p
        if p > lower and e > 0 and not fang(m * p * p, e):
            L, g, hits = profile(b)
            assert g * p <= s - m - 2 * L + 1 and e <= (p + 1) * (s - m) - L
            assert e >= L or hits >> e & 1
            stats["terminal squares"] += 1
        hi = (s + isqrt(s * (s + D) - 1)) // D
        if hi <= excluded:
            return
        if hi - excluded <= 3000:
            lo = nextprime(excluded)
        else:
            lo = excluded + 1
        if lo > hi:
            return
        Q = (s * (lo + 1) - 1) // (D * lo - s)
        nmax = max(m * s * x * (x + 1) // (D * x - s) for x in (lo, hi))
        terminal_check(b, m, s, lo, hi, Q, nmax, s * (hi + 1), stats)
        return
    if s * (excluded + 2) ** r <= 2 * m * (excluded + 1) ** r:
        return
    p = nextprime(excluded)
    while s * (p + 1) ** r > 2 * m * p**r:
        power = scale = 1
        for a in range(1, r + 1):
            power *= p
            scale += power
            n, t = m * power, s * scale
            if t >= 2 * n:
                if a == r and t > 2 * n and not fang(n, t - 2 * n):
                    L, g, hits = profile(b + ((p, a),))
                    e = t - 2 * n
                    assert e <= t - n - L and (e >= L or hits >> e & 1)
                break
            if a < r:
                search(b + ((p, a),), n, t, r - a, stats)
        p = nextprime(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 4**2 < 2 * 3**2
    for k in range(3, 10):
        stats = Counter()
        search((), 1, 1, k, stats)
        print(k, dict(stats), flush=True)
