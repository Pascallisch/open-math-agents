"""Verify the 28 factorizations used for the widest excess-10 pair windows."""

import json
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path


def certified_pair_ranges():
    """Return (sigma, deficit) pairs for which no ordered distinct final primes exist."""
    path = Path(__file__).with_name("fifteen-wide-factors.json")
    data = json.loads(path.read_text())
    proofs = {p: (witness, factors) for p, witness, factors in data["prime_proofs"]}

    @lru_cache(None)
    def verify_prime(p):
        if p < 10**6:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[p]
        assert factors and all(1 < q < p for q in factors) and prod(factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in set(factors):
            verify_prime(q)
            assert pow(witness, (p - 1) // q, p) != 1
        # The element has order p-1, so the full group of units has at least p-1 elements.

    verified = set()
    for sigma, deficit, factors in data["terminal_ranges"]:
        assert min(sigma, deficit) > 0 and gcd(sigma, deficit) == 10
        s, d = sigma // 10, deficit // 10
        numerator = s * (s + d) - d
        assert prod(factors) == numerator
        divisors = [1]
        for prime, exponent in Counter(factors).items():
            verify_prime(prime)
            divisors = [v * prime**j for v in divisors for j in range(exponent + 1)]
        # (dp-s)(dq-s) = s(s+d)-d. Deficiency of the proper prefix including p
        # makes the first factor positive. Distinct p < q makes it the smaller one.
        for x in divisors:
            y = numerator // x
            if x < y:
                assert (x + s) % d or (y + s) % d
        verified.add((sigma, deficit))
    assert len(verified) == len(data["terminal_ranges"])
    return verified


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(len(certified_pair_ranges()), "wide terminal ranges verified")
