"""Prove a prime-by-prime deadline and unavoidable product divisors at rank 584."""

from heapq import heappop, heappush
from math import gcd, isqrt, prod
from pathlib import Path
import json

A = 147665553408
B = 147793734935
C = 110881
K = 584
LO = 665311
HI = 1201303
small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
here = Path(__file__).resolve().parent


def valuation(n, p):
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def solve():
    sieve = bytearray([1]) * (HI + 1)
    for i in range(2, isqrt(HI) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes((HI - i * i) // i + 1)
    ps = [p for p in range(LO, HI + 1, 2) if sieve[p] and gcd(p + 1, B) == 1]
    deadlines = []
    n = A
    d = B
    for j in range(K):
        left = K - j

        def can(i):
            return n * prod(p + 1 for p in ps[i : i + left]) > d * prod(
                ps[i : i + left]
            )

        lo = j
        hi = len(ps) - left + 1
        assert can(lo)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if can(mid):
                lo = mid
            else:
                hi = mid
        deadlines.append(lo)
        n *= ps[j] + 1
        d *= ps[j]
    assert deadlines == sorted(deadlines)
    G = 1
    result = {}
    for ell in small:
        heap = []
        opened = 0
        cost = 0
        for hi in deadlines:
            while opened <= hi:
                heappush(heap, valuation(ps[opened] + 1, ell))
                opened += 1
            cost += heappop(heap)
        if cost:
            result[ell] = cost
            G *= ell**cost
    modulus = A * G
    assert gcd(modulus, B) == 1
    residue = (-C * pow(B, -1, modulus)) % modulus
    (here / "deadlines.tsv").write_text(
        "".join(f"{i + 1}\t{ps[v]}\n" for i, v in enumerate(deadlines))
    )
    output = dict(
        rank=K,
        eligible=len(ps),
        appended_valuations=result,
        valuation_of_prefactor={p: valuation(A, p) for p in small if A % p == 0},
        modulus_bits=modulus.bit_length(),
        residue_hex=hex(residue),
        last=ps[deadlines[-1]],
    )
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    solve()
