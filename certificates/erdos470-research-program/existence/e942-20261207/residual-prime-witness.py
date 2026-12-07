"""Replay the explicit proper-divisor witnesses independently of the residual inverse."""

import hashlib
import json
from math import prod
from pathlib import Path


directory = Path(__file__).resolve().parent
data = json.loads((directory / "residual-prime-parameters.json").read_text())
expected = {
    752: (1050, "2554cfae4c23c39283bd4336991fb80e906622516f5a4cdcc2e9544e427e3b0b"),
    1051: (1402, "954e6dcd4d63423f1a291a8e7c8099df20bde197f08069654b7d28825fb7a0bb"),
}


def sigma(factors):
    return prod((p**(h + 1) - 1) // (p - 1) for p, h in factors)


for case in data["pairs"]:
    digits = case["digits_Q"]
    squares = data["square_prime_certificates"][:case["squares"]]
    common = [(3, 2), (5, 1), (7, 1)] + data["initial_prime_powers"]
    common += [(row[0], 2) for row in squares]
    for positive in (True, False):
        key = "positive_F_terminal" if positive else "negative_F_terminal"
        factors = sorted(common + [(case[key][0], 1)], key=lambda row: row[0])
        n = prod(p**h for p, h in factors)
        total = sigma(factors)
        excess = total - 2 * n
        assert (excess > 0) if positive else (excess < 0)
        if not positive:
            print(f"Q digits {digits}, negative terminal: N = 315Q is deficient")
            continue
        for p, exponent in factors:
            deletion = [(q, h - int(q == p)) for q, h in factors]
            assert sigma(deletion) < 2 * (n // p)
        rows = (directory / f"residual-prime-witness-{digits}.txt").read_text().splitlines()
        divisors = []
        for row in rows:
            assert len(row) == len(factors) and row.isascii() and row.isdigit()
            exponents = [int(digit) for digit in row]
            assert all(e <= h for e, (_, h) in zip(exponents, factors))
            divisor = prod(p**e for e, (p, _) in zip(exponents, factors))
            assert 0 < divisor < n and n % divisor == 0
            divisors.append(divisor)
        assert divisors == sorted(set(divisors))
        assert sum(divisors) == excess and total - n - sum(divisors) == n
        serialized = "".join(str(value) + "\n" for value in divisors).encode("ascii")
        digest = hashlib.sha256(serialized).hexdigest()
        assert (len(divisors), digest) == expected[digits]
        print(f"Q digits {digits}, positive terminal: all {len(factors)} one-prime deletions deficient")
        print(f"{len(divisors)} distinct proper divisors sum to the actual excess; complement sums to N")
        print(f"SHA256 of sorted decimal divisors with newlines: {digest}")
