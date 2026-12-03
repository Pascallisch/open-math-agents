"""Search all free exponents and three fresh ordered primes in the excess-18 family."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import json, sys

HERE = Path(__file__).resolve().parent
prime_api = run_path(str(HERE.parent / "signed-excess/last.py"))
B = 13**2 * 19**2
V = 183 * 381


def geo(p, z):
    return (p * z - 1) // (p - 1)


def upper(h, s, t, minimum):
    D = t * s - 2 * (t - 1) * h
    assert D
    if D < 0:
        return t * s, (t - 1) * h
    z = t**minimum
    if D * z >= s:
        return 0, 1
    while D * z * t < s:
        z *= t
    return geo(t, z) * s, z * h


def by_residue(h, s, t, minimum, p, E, D, counts):
    """Try every q in a short residue interval for an increasing terminal quotient."""
    z0 = t**minimum
    first_t = t * s * z0 - s - (t - 1) * E
    low = max(p + 1, -((-first_t) // (s - D * z0)))
    high = (t * s - 1) // (-D)
    g = gcd(s, z0)
    if high < low or ((t - 1) * E) % g:
        return []
    modulus = z0 // g
    if high - low > 16 * modulus:
        return None
    residue = (-((t - 1) * E // g) * pow(s // g, -1, modulus) - 1) % modulus
    out = []
    for q in range(low + (residue - low) % modulus, high + 1, modulus):
        counts["residue_quotients"] += 1
        denom = t * s + D * q
        assert denom > 0
        z, rem = divmod(s * (q + 1) + (t - 1) * E, denom)
        if rem or z < z0:
            continue
        v = z
        exponent = 0
        while v % t == 0:
            v //= t
            exponent += 1
        if v == 1 and (
            (t == 7 and exponent % 3 == 0) or (t == 3 and exponent % 3 != 2)
        ):
            out.append((z, q))
    return out


def last(h, s, t, minimum, p, E, counts, remaining=False):
    D = t * s - 2 * (t - 1) * h
    assert D
    F = (t - 1) * (2 * h * s - E * D)
    if remaining and D < 0:
        assert F > 0
        options = by_residue(h, s, t, minimum, p, E, D, counts)
        if options is not None:
            yield from options
            return
    cap = (s - 1) // D if D > 0 else (F - s) // (-D)
    z = t**minimum
    exponent = minimum
    step = 3 if remaining and t == 7 else 1
    while z <= cap:
        if remaining and t == 3 and exponent % 3 == 2:
            z *= t
            exponent += 1
            continue
        counts["exponent_tests"] += 1
        denom = s - D * z
        if F % denom == 0:
            q, rem = divmod(t * s * z - s - (t - 1) * E, denom)
            if not rem and q > p:
                yield z, q
        z *= t**step
        exponent += step


def inputs(t, e, remaining=False):
    u = 10 - t
    minimum = (6 if u == 7 else 66) if remaining else (2 if u == 7 else 4)
    h = B * t**e
    s = V * geo(t, t**e)
    if 18 % gcd(2 * 3969 * B, s):
        return u, minimum, []
    n, d = upper(h, s, u, minimum)
    rcap = 7 * n // (2 * d - n) + 1
    rows = []
    for r in prime_api["primes"](rcap):
        if r <= 19 or r % 3 != 1 or n * (r + 1) ** 3 <= 2 * d * r**3:
            continue
        a, b = h * r, s * (r + 1)
        if 18 % gcd(2 * a * u, b):
            continue
        num, den = upper(a, b, u, minimum)
        pcap = (num + isqrt(2 * num * den)) // (2 * den - num)
        if pcap > r:
            rows.append((r, pcap, a, b))
    return u, minimum, rows


def eligible_primes(limit):
    """Store only primes 1 modulo 3, sieving consecutive blocks of odd numbers."""
    assert limit < 2**32
    small = [3, 5, 7] + prime_api["primes"](isqrt(limit))
    table = array("I")
    for low in range(11, limit + 1, 2000000):
        high = min(limit + 1, low + 2000000)
        size = (high - low + 1) // 2
        keep = bytearray([1]) * size
        for p in small:
            if p * p >= high:
                break
            start = max(p * p, ((low + p - 1) // p) * p)
            if start % 2 == 0:
                start += p
            pos = (start - low) // 2
            if pos < size:
                keep[pos::p] = bytes(1 + (size - 1 - pos) // p)
        residue = ((1 - low) * 2) % 3
        table.extend(low + 2 * i for i in range(residue, size, 3) if keep[i])
    return table


def run(t, e, remaining=False):
    u, minimum, rows = inputs(t, e, remaining)
    largest = max((cap for r, cap, h, s in rows), default=19)
    table = eligible_primes(largest)
    counts = Counter()
    for r, cap, h, s in rows:
        for i in range(bisect_right(table, r), bisect_right(table, cap)):
            p = table[i]
            n = h * p
            v = s * (p + 1)
            if 18 % gcd(2 * n * u, v):
                continue
            counts["penultimate_primes"] += 1
            for z, q in last(n, v, u, minimum, p, 18, counts, remaining):
                assert v * geo(u, z) * (q + 1) == 2 * n * z * q + 18
                record = dict(
                    t=t, e=e, free=u, Z=str(z), r=r, p=p, q=str(q), N=str(n * z * q)
                )
                (HERE / "ALERT-primary.json").write_text(json.dumps(record) + "\n")
                raise ArithmeticError("Verify the terminal and the integer.")
    print(
        json.dumps(
            dict(fixed=t, exponent=e, rows=len(rows), largest_p=largest, counts=counts),
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__ or list(HERE.glob("ALERT*")):
        raise SystemExit("Check alerts and enable assertions.")
    assert (9, 101) in set(last(35, 48, 3, 2, 7, 18, Counter()))
    assert (27, 7) in set(last(5, 6, 3, 2, 5, 30, Counter()))
    assert list(eligible_primes(3000007)) == [
        p for p in prime_api["primes"](3000007) if p % 3 == 1
    ]
    assert (27, 7) in set(last(5, 6, 3, 2, 5, 30, Counter(), True))
    remaining = "--remaining" in sys.argv
    for item in (v for v in sys.argv[1:] if v != "--remaining"):
        t, e = map(int, item.split(","))
        assert (t == 3 and e >= 4) or (t == 7 and e >= 2)
        run(t, e, remaining)
