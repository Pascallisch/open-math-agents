"""Verify the claimed extremum by bounding p directly and testing narrow q intervals."""

from math import gcd, isqrt, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
A = 7 * 183 * 381
B = 4 * 169 * 361


def eligible(p):
    return (
        p > 19
        and p % 3 == 1
        and 18 % gcd(2 * 3969 * 169 * 361 * p, 183 * 381 * (p + 1)) == 0
    )


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def proves_composite(n):
    if n <= 10000:
        return not small_prime(n)
    # Only a composite conclusion is used here. Any undecided integer remains.
    d = n - 1
    while d % 2 == 0:
        d //= 2
    for a in (2, 5, 7, 11, 13):
        if gcd(a, n) > 1 or pow(a, n - 1, n) != 1:
            return True
        t = d
        x = pow(a, d, n)
        if x == 1:
            continue
        while t < n - 1 and x != n - 1:
            x = x * x % n
            t *= 2
        if x != n - 1:
            return True
    return False


def check():
    v = json.loads((ROOT / "crossing.json").read_text())
    tree = json.loads((ROOT / "prime-cert.json").read_text())
    H, G = v["reciprocal_numerator"], v["reciprocal_denominator"]
    winner = tuple(v["primes"])

    def certified(n):
        if n <= 10000:
            assert small_prime(n)
            return
        rows = tree[str(n)]
        assert prod(t**e for t, e, a in rows) == n - 1 and len(
            {t for t, e, a in rows}
        ) == len(rows)
        for t, e, a in rows:
            assert 2 <= t < n and e >= 1
            certified(t)
            assert pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // t, n) - 1, n) == 1

    for p in winner:
        certified(p)
        assert eligible(p)
    den = B * prod(winner)
    delta = A * prod(p + 1 for p in winner) - 2 * den
    assert delta > 0 and G * den == H * delta
    found = set()
    checks = 0
    qtests = 0
    # r satisfies r < 7A/(2B-A), followed by the exact cube inequality.
    for r in range(21, 7 * A // (2 * B - A) + 1, 2):
        if A * (r + 1) ** 3 <= 2 * B * r**3:
            break
        if not eligible(r) or not small_prime(r):
            continue
        n = A * (r + 1)
        d = B * r
        gap = 2 * d - n
        if gap <= 0:
            assert gap and d * G < H
            continue
        P = 3 * n // gap
        assert G * d * min(P, n // gap) < H
        # Combining q < n(p+1)/(gap*p-n) with H/G <= d*P*q bounds p.
        diff = H * gap - G * d * P * n
        if diff > 0:
            P = min(P, (H * n + G * d * P * n) // diff)
        lo = max(r + 1, n // gap + 1)
        for p in range(lo + (1 - lo) % 3, P + 1, 3):
            e = gap * p - n
            n2 = n * (p + 1)
            d2 = d * p
            # A competitor must have H/G <= d2*q/(n2-e*q).
            qlo = max(p + 1, -((-H * n2) // (H * e + G * d2)))
            qhi = (n2 - 1) // e
            if qlo > qhi:
                continue
            if not eligible(p) or proves_composite(p):
                continue
            checks += 1
            for q in range(qlo + (1 - qlo) % 3, qhi + 1, 3):
                if eligible(q):
                    qtests += 1
                    if not proves_composite(q):
                        found.add((r, p, q))
    assert found == {winner}
    # For a>=66, b>=39 the sharper exact finite-seed loss is below the minimum.
    x, y = 3**67, 7**40
    seed = 169 * 361
    assert (2 * seed * (x + y - 1) + 378) * H < G * seed * (x - 1) * (y - 1)
    # b is a multiple of three, a+1 is coprime to three.
    tail = prod(winner)
    assert (tail - 4) % 9 == 3
    print(
        "unique maximizing triple",
        winner,
        "qualifying (r,p) intervals",
        checks,
        "q compositeness tests",
        qtests,
    )
    print(
        "all candidate solutions require a <= 64 or b <= 36 after the exponent residue restrictions"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()
