"""Independently certify all 584 endpoint comparisons and forced prime-power counts."""

from bisect import bisect_right
from math import gcd, isqrt, prod
from pathlib import Path
import json

here = Path(__file__).resolve().parent
M = 443381204805
S = prod(p + 1 for p in (3, 5, 7, 11, 577, 665303))


def check():
    data = json.loads((here / "results.json").read_text())
    base = [
        q
        for q in range(2, isqrt(1201303) + 1)
        if all(q % d for d in range(2, isqrt(q) + 1))
    ]
    pool = [
        q
        for q in range(665311, 1201304, 2)
        if gcd(q + 1, M // 3) == 1 and all(q % d for d in base if d * d <= q)
    ]
    assert len(pool) == data["eligible"]
    lines = (here / "deadlines.tsv").read_text().splitlines()
    assert len(lines) == 584
    bounds = []
    for j, line in enumerate(lines):
        i, H = map(int, line.split())
        assert i == j + 1
        u = bisect_right(pool, H) - 1
        assert pool[u] == H and u >= j
        lead = pool[:j]
        rem = 584 - j

        def positive(k):
            ps = lead + pool[k : k + rem]
            assert len(ps) == len(set(ps)) == 584
            return S * prod(p + 1 for p in ps) > 2 * M * prod(ps)

        assert positive(u)
        assert u + rem == len(pool) or not positive(u + 1)
        bounds.append(u)
    limits = {}
    for ell in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        power = ell
        total = 0
        while power <= 1201304:
            # Up to each deadline at most this many entries can escape divisibility by power.
            free = [i for i, p in enumerate(pool) if (p + 1) % power]
            least = max(
                [0] + [j + 1 - bisect_right(free, u) for j, u in enumerate(bounds)]
            )
            total += least
            if least == 0:
                break
            power *= ell
        if total:
            limits[ell] = total
    assert limits == {int(p): v for p, v in data["appended_valuations"].items()}
    modulus = (S // 6) * prod(p**v for p, v in limits.items())
    x = int(data["residue_hex"], 16)
    assert 0 <= x < modulus and gcd(M // 3, modulus) == 1
    assert ((M // 3) * x + 110881) % modulus == 0 and modulus.bit_length() == data[
        "modulus_bits"
    ]
    print(
        "verified",
        len(bounds),
        "deadlines;",
        limits,
        "modulus bits",
        modulus.bit_length(),
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()
