"""Prove a size lower bound for odd N with sigma(N)=2N+9 and 3 not dividing N."""
from fractions import Fraction
from math import gcd, prod
import argparse


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = b"\0\0"
    for prime in range(2, int(limit ** 0.5) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = bytes((limit - start) // prime + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def minimum_cost(p, cap, forbidden, scale):
    power = p * p
    while power <= cap:
        geometric = (power * p - 1) // (p - 1)
        if geometric % 8 in (1, 3) and gcd(geometric, forbidden) == 1:
            return (power ** scale).bit_length() - 1
        power *= p * p
    return None


def run(digits, cutoff, scale, bad_limit):
    cap = 10 ** digits
    budget = (cap ** scale).bit_length() - 1
    forbidden = prod(r for r in primes_to(bad_limit) if r == 3 or r % 8 in (5, 7))
    # Each index allows any expenditure up to its budget. Equal unit costs are
    # rounded down, and each abundancy contribution is rounded up to saturation.
    best = [Fraction(1)] * (budget + 1)
    items = []
    for p in primes_to(cutoff):
        if p < 5:
            continue
        cost = minimum_cost(p, cap, forbidden, scale)
        if cost is None:
            continue
        items.append((p, cost, Fraction(p, p - 1)))
    # Every larger prime has exponent at least two. Repeated identical upper
    # bounds cover any possible selection of these distinct large bases.
    tail_base = cutoff + 1
    tail_cost = ((tail_base ** 2) ** scale).bit_length() - 1
    tail_count = budget // tail_cost
    items.extend([(tail_base, tail_cost, Fraction(tail_base, tail_base - 1))] * tail_count)
    for _, cost, benefit in items:
        for b in range(budget, cost - 1, -1):
            alternative = best[b - cost] * benefit
            if alternative > best[b]:
                best[b] = alternative
    result = best[-1]
    print(f"10^{digits} cutoff={cutoff} scale={scale} bad_limit={bad_limit} budget={budget} "
          f"tail_items={tail_count} upper={result} upper_decimal={float(result):.12f} excludes={result<=2}")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("digits", type=int)
    parser.add_argument("--cutoff", type=int, default=499)
    parser.add_argument("--scale", type=int, default=8)
    parser.add_argument("--bad-limit", type=int, default=4000)
    a = parser.parse_args()
    run(a.digits, a.cutoff, a.scale, a.bad_limit)
