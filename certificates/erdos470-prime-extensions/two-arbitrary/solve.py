"""Exhaust two new odd prime powers at a fixed positive excess on each selected core."""

from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent
source = root.parent / "repeated-witness"
manifest = source / "cores.json"
expected = "904e641b3326bbb1cc8205e630f39b54ea23dd133d1f93e0e72be92ddffd2162"


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    for d in range(2, n + 1):
        if flags[d]:
            flags[d * d :: d] = bytes(len(flags[d * d :: d]))
    return [v for v in range(3, n + 1, 2) if flags[v]]


def composite(q):
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q > a and (q % a == 0 or pow(a, q - 1, q) != 1):
            return True
    return False


def test_terminals(P, S, p, targets):
    delta = 2 * P - S
    if delta <= 0:
        return
    for e in targets:
        q, rem = divmod(S - e, delta)
        if not rem and q > p:
            yield q, q, e
    # All exceptions to the unique quotient have delta*q <= the target.
    small = max(targets) // delta
    choices = list(range(p + 1, small + 1))
    quotient, remainder = divmod(2 * P, delta)
    if remainder and quotient > max(p, small):
        choices.append(quotient)
    for q in choices:
        K = 2 * P - delta * q
        if K <= 0:
            continue
        for e in targets:
            G, rem = divmod(delta + e, K)
            if rem or G <= q:
                continue
            Q = 1 + (q - 1) * G
            z = Q
            while z % q == 0:
                z //= q
            if z == 1:
                yield q, Q, e


def scan_core(m, s, previous, es, primes, counts):
    d = 2 * m - s
    assert 0 < d and min(es) > 0 and max(es) < s
    lo = max(previous, s // d)
    hi = (4 * m - 1) // d
    for i in range(bisect_right(primes, lo), bisect_right(primes, hi)):
        p = primes[i]
        if m % p == 0:
            continue
        if s * p * p <= 2 * m * (p - 1) ** 2:
            break
        active = [e for e in es if e % gcd(2 * m * p, s) == 0]
        if not active:
            continue
        counts["first_prime_choices"] += 1
        D = p * s - 2 * (p - 1) * m
        assert D
        if D > 0:
            upper = (s - 1) // D
        else:
            qmax = (2 * (p - 1) * m - 1) // (-D)
            if qmax <= p:
                continue
            upper = qmax * (2 * p * s * s + 2 * (p - 1) * max(active) + 2 * s)
        z = p
        c = 1
        while z <= upper:
            P = m * z
            S = s * ((p * z - 1) // (p - 1))
            assert 2 * P > S
            allowed = [e for e in active if e % gcd(2 * P, S) == 0]
            if allowed:
                counts["prime_power_prefixes"] += 1
                counts["excess_tests"] += len(allowed)
                for q, Q, e in test_terminals(P, S, p, allowed):
                    assert 2 * P * Q + e == S * ((q * Q - 1) // (q - 1))
                    if P % q == 0:
                        continue
                    if composite(q):
                        counts["proven_composite_terminals"] += 1
                    else:
                        yield p, c, q, Q, e
            z *= p
            c += 1


if __name__ == "__main__":
    if not __debug__ or (root / "ALERT.json").exists():
        raise SystemExit("Inspect the candidate alert and enable assertions.")
    assert (7, 49, 36) in test_terminals(45, 78, 5, [36])
    assert (53, 53, 306) in test_terminals(315, 624, 7, [306])
    cores = json.loads(manifest.read_text())
    assert (
        sha256(json.dumps(cores, separators=(",", ":")).encode()).hexdigest()
        == expected
    )
    assert (11, 121, 1570) in test_terminals(675, 1240, 5, (1570,))
    for m, s, prev, p, c, q, b, e in (
        (27, 40, 3, 5, 1, 7, 1, 30),
        (27, 40, 3, 5, 2, 11, 1, 30),
        (189, 320, 7, 11, 1, 13, 2, 18),
    ):
        assert (p, c, q, q**b, e) in scan_core(
            m, s, prev, (e,), sieve((4 * m - 1) // (2 * m - s)), Counter()
        )
    primes = sieve(20000)
    ct = Counter()
    for a, b, fs, es in cores:
        m = 3**a * 7**b * prod(fs)
        s = (
            ((3 ** (a + 1) - 1) // 2)
            * ((7 ** (b + 1) - 1) // 6)
            * prod(p + 1 for p in fs)
        )
        assert fs[-1] > max(es)
        assert 4 * m <= 20000 * (2 * m - s)
        for p, c, q, Q, e in scan_core(m, s, fs[-1], es, primes, ct):
            out = dict(
                a=a,
                b=b,
                fs=fs,
                p=str(p),
                c=c,
                q=str(q),
                Q=str(Q),
                e=e,
                n=str(m * p**c * Q),
            )
            (root / "ALERT.json").write_text(json.dumps(out) + "\n")
            raise ArithmeticError(
                "Independently establish primality and verify the witness."
            )
    print("cores", len(cores), "counts", dict(ct), "candidates", 0)
