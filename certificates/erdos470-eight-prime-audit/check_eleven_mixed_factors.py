"""Verify the low-prime mixed-tail factorizations for the 5-free eleven-factor case."""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json

SEED = 49_766_871
SIGMA = 99_532_800
START, STOP = 105667, 106000


def verify(path):
    data = json.loads(path.read_text())
    proofs = {p: (witness, factors) for p, witness, factors in data["prime_proofs"]}

    @lru_cache(None)
    def prove_prime(p):
        if p < 10**6:
            assert p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[p]
        assert all(1 < q < p for q in factors) and prod(factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in set(factors):
            prove_prime(q)
            assert gcd(pow(witness, (p - 1) // q, p) - 1, p) == 1

    seen = set()
    divisor_checks = 0
    for p, factorization, deficit_factors in data["resultants"]:
        assert p not in seen
        seen.add(p)
        a, s = SEED * p // 3, SIGMA * (p + 1) // 6
        d = a - s
        assert d > 0 and gcd(a, s) == 1
        h = a * s
        assert prod(deficit_factors) == d and prod(factorization) == (h - d)**2 - h*s
        divisors = [1]
        for prime, exponent in Counter(factorization + deficit_factors).items():
            prove_prime(prime)
            divisors = [x * prime**j for x in divisors for j in range(exponent + 1)]
        for v in divisors:
            discriminant = s*s + 4*d*(s + v)
            root = isqrt(discriminant)
            if root*root != discriminant:
                continue
            t, remainder = divmod(s + root, 2*d)
            if remainder or t <= p:
                continue
            assert v == d*t*t - s*(t + 1)
            u, remainder = divmod(s*(t*t + t + 1) - 1, v)
            assert remainder or u <= p or u == t, (p, t, u)
        divisor_checks += len(divisors)

    admissible = {
        p for p in range(START, STOP)
        if all(p % q for q in range(2, isqrt(p) + 1))
        and gcd(SEED * p // 3, SIGMA * (p + 1) // 6) == 1
    }
    assert admissible == seen and len(seen) == 17 and divisor_checks == 1268
    print("Admissible first primes", len(seen))
    print("Divisors checked", divisor_checks)
    print("Stored prime certificates", len(proofs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify(Path(__file__).with_name("eleven-mixed-factors.json"))
