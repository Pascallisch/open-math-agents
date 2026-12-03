"""Independent interval enumeration by the exact remaining prime power."""

from math import isqrt
import json


def divisors(n):
    result = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if n // d != d:
                result.append(n // d)
    return sorted(result)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def certificate(n, E):
    ds = [d for d in divisors(n) if d < n and d <= E]
    upper = (1 << (E + 1)) - 1
    table = [1]
    for d in ds:
        table.append((table[-1] | (table[-1] << d)) & upper)
    assert (table[-1] >> E) & 1
    # Prefer a short certificate if a running partial sum permits a large divisor.
    left = E
    chosen = []
    for i in reversed(range(len(ds))):
        d = ds[i]
        if left >= d and (table[i] >> (left - d)) & 1:
            chosen.append(d)
            left -= d
    assert left == 0 and sum(chosen) == E and len(set(chosen)) == len(chosen)
    return chosen


def run(square, no5, H):
    out = []
    for g0 in range(1, (isqrt(H) if square else H) + 1, 2):
        if no5 and g0 % 5 == 0:
            continue
        g = g0**2 if square else g0
        s = sum(divisors(g))
        if s > H:
            continue
        d = 2 * g - s
        if not d:
            raise ArithmeticError("Perfect cofactor requires a separate case.")
        cap = (2 * g - 1) // d if d > 0 else (H - s) // (-d)
        for p in range(3, cap + 1, 2):
            if (p == 5 and no5) or g % p == 0 or not is_prime(p):
                continue
            K = 2 * g - p * d
            assert K > 0
            low = (s + K - 1) // K
            high = ((p - 1) * H + s) // (p * K)
            P = 1
            e = 0
            while P < low:
                P *= p
                e += 1
            while P <= high:
                if not square or e % 2 == 1:
                    n = g * P * p
                    m = g * P
                    z = sum(divisors(n)) - 2 * n
                    assert 0 < z <= H and sum(divisors(m)) >= 2 * m
                    out.append((z, n, p))
                P *= p
                e += 1
    assert out and all(z == H for z, n, p in out)
    examples = sorted({n for z, n, p in out})
    print(
        json.dumps(
            dict(
                square=square,
                no5=no5,
                threshold=H,
                all_hits=sorted(out),
                excess_subsets={str(n): certificate(n, H) for n in examples},
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for row in (
        (False, False, 138),
        (False, True, 2730),
        (True, False, 921),
        (True, True, 1241331),
    ):
        run(*row)
