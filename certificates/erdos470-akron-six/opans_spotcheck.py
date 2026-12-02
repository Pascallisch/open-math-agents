"""Independent exact divisor-sum and explicit-subset checks on evenly spaced archive records."""

import argparse
import json
from math import isqrt, prod
from pathlib import Path


def prime(n):
    if n == 2:
        return True
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


def witness(ps, es):
    n = prod((p**a for p, a in zip(ps, es)))
    ss = [sum(p**j for j in range(a + 1)) for p, a in zip(ps, es)]
    s = prod(ss)
    E = s - 2 * n
    primitive = all((s // t * (t - p**a) < 2 * (n // p) for p, a, t in zip(ps, es, ss)))
    assert E >= 0
    ds = [1]
    for p, a in zip(ps, es):
        old = ds[:]
        v = 1
        for _ in range(a):
            v *= p
            if v > E:
                break
            ds.extend(d * v for d in old if d * v <= E)
    ds = sorted(d for d in ds if d < n)
    for cap in (8000, 65536, 500000):
        total = 0
        lists = [1]
        i = 0
        while i < len(ds) and total + ds[i] <= cap:
            total += ds[i]
            lists.append(lists[-1] | lists[-1] << ds[i])
            i += 1
        rem = E
        take = []
        for d in reversed(ds[i:]):
            if rem <= total and lists[-1] >> rem & 1:
                break
            if d <= rem:
                take.append(d)
                rem -= d
        if rem > total or not lists[-1] >> rem & 1:
            continue
        while i and rem:
            i -= 1
            if lists[i] >> rem & 1:
                continue
            d = ds[i]
            take.append(d)
            rem -= d
        assert (
            rem == 0
            and sum(take) == E
            and (len(take) == len(set(take)))
            and all(d < n and n % d == 0 for d in take)
        )
        return (n, E, primitive, take)
    raise ValueError(ps, es, n, E)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--samples", type=int, default=512)
    a = p.parse_args()
    N = a.file.stat().st_size
    counts = [0, 0]
    with a.file.open("rb") as src, a.output.open("w") as out:
        for i in range(a.samples):
            x = (2 * i + 1) * N // (2 * a.samples)
            src.seek(x)
            src.readline()
            while True:
                offset = src.tell()
                s = src.readline().decode().strip()
                if s and s[0].isdigit() and ("^e5" in s):
                    break
            bases = [v.split("^")[0] for v in s.split()]
            ps = list(map(int, bases[:-1]))
            q = bases[-1]
            if q == "q":
                lo, hi = map(int, src.readline().decode().strip()[3:].split(" -> "))
                lo = max(lo, ps[-1] + 2)
                q = lo + (hi - lo) * (i % 7) // 7 | 1
                while q <= hi and (not prime(q)):
                    q += 2
                if q > hi:
                    q = lo | 1
                while q <= hi and (not prime(q)):
                    q += 2
                assert q <= hi
            else:
                q = int(q)
            ps.append(q)
            assert ps == sorted(set(ps)) and all(prime(v) for v in ps)
            assert src.readline().startswith(b"With {")
            es = list(
                map(int, src.readline().decode().strip().strip("{}, ").split(", "))
            )
            n, E, pw, ds = witness(ps, es)
            counts[pw] += 1
            out.write(
                json.dumps(
                    {
                        "offset": offset,
                        "primes": ps,
                        "exponents": es,
                        "n": str(n),
                        "excess": str(E),
                        "primitive": pw,
                        "divisors": [str(v) for v in ds],
                    },
                    separators=(",", ":"),
                )
                + "\n"
            )
    print(
        "explicit proper-divisor subsets",
        sum(counts),
        "primitive",
        counts[1],
        "nonprimitive",
        counts[0],
        flush=True,
    )


if __name__ == "__main__":
    main()
