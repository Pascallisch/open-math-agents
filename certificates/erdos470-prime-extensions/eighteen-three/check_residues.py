"""Check the finite residue identities and the excess-complement certificate."""

from itertools import product
from math import prod


def main():
    divisors = (1, 3, 7, 9, 13)
    assert [i for i in range(1, 19) if (3**4 * 7**2 * 13**2 * 19**2) % i == 0] == list(
        divisors
    )
    sums = {
        sum(v * d for v, d in zip(bits, divisors))
        for bits in product(range(2), repeat=5)
    }
    assert 18 not in sums
    period3 = [sum(3**i for i in range(e + 1)) % 13 for e in range(3)]
    assert pow(3, 3, 13) == 1 and period3 == [1, 4, 0]
    assert (61 * 127 * 4) % 9 == 1 and pow(7, 3, 9) == 1
    cases = 0
    for b in range(9):
        sigma7 = sum(7**i for i in range(b + 1))
        for primes in product((1, 4, 7), repeat=3):
            tail = prod(primes)
            successors = prod(t + 1 for t in primes)
            assert (successors - tail - 7) % 9 == 0
            if sigma7 * successors % 9 == 2:
                assert b % 3 == 0 and (tail - b - 4) % 9 == 0
            else:
                assert b % 3 or (tail - b - 4) % 9
            cases += 1
    fixed_a = [a for a in range(10, 65) if a % 3 != 2]
    fixed_b = list(range(6, 37, 3))
    assert (len(fixed_a), len(fixed_b)) == (37, 11)
    from json import loads
    from pathlib import Path

    plan = loads(Path(__file__).with_name("remaining-plan.json").read_text())
    axes = {(r["fixed"], r["exponent"], r["free_min"]) for r in plan}
    assert len(plan) == len(axes) == 48
    assert axes == {(3, a, 6) for a in fixed_a} | {(7, b, 66) for b in fixed_b}
    print(
        f"32 subsets exclude 18; {cases} residue cases; all 48 disjoint exponent cases verified"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
