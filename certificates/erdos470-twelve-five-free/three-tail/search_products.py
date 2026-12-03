"""Search the fixed seven-prime core by bounding products of the remaining primes."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod

from flint import fmpz


A, B = 16_588_800, 16_588_957


def factor(n):
    pieces = [(int(p), e) for p, e in fmpz(n).factor()]
    assert all(e >= 1 and fmpz(p).is_prime() for p, e in pieces)
    assert prod(p**e for p, e in pieces) == n
    return sorted(pieces)


def product_bounds(h, g, minimum):
    """All three tail primes are >= minimum. Return inclusive product bounds."""
    deficit = g * minimum**2 - h * (minimum + 1)**2
    if deficit <= 0:
        return None
    lower = max(minimum, 3 * h // (g - h))**3 + 1
    upper = (h * minimum**2 * (minimum + 1)**2 - 1) // deficit
    return lower, upper


def residues(lower, upper, g, modulus):
    wanted = -pow(g, -1, modulus)
    return range(lower + (wanted - lower) % modulus, upper + 1, modulus)


def prime_triples(h, g, minimum, bounds, small_primes, counts):
    for value in residues(*bounds, g, 8 * h):
        counts["three_prime_products"] += 1
        if gcd(value, small_primes) > 1:
            continue
        counts["factorizations"] += 1
        pieces = factor(value)
        if len(pieces) != 3 or any(e != 1 for _, e in pieces):
            continue
        c, d, e = (p for p, _ in pieces)
        if c >= minimum and h * (c + 1) * (d + 1) * (e + 1) == g * value + 1:
            yield c, d, e


def prime_pairs(h, g, c, counts):
    """Resolve the last two primes after a fixed third prime c."""
    deficit = g - h
    dmin = max(c + 1, h // deficit + 1)
    if h * (dmin + 1)**2 <= g * dmin**2:
        return
    upper = (h * dmin * (dmin + 1) - 1) // (deficit * dmin - h)
    values = residues(dmin**2 + 1, upper, g, 4 * h)
    if upper // (4 * h) > 256:
        # (deficit*d-h)(deficit*e-h)=h*g-deficit.
        counts["pair_factorizations"] += 1
        k = h * g - deficit
        factors = factor(k)
        for powers in product(*[[p**j for j in range(v + 1)] for p, v in factors]):
            x = prod(powers)
            if x * x >= k:
                continue
            d, a = divmod(x + h, deficit)
            e, b = divmod(k // x + h, deficit)
            if a == b == 0 and c < d < e and fmpz(d).is_prime() and fmpz(e).is_prime():
                assert h * (d + 1) * (e + 1) == g * d * e + 1
                yield d, e
        return
    for u in values:
        counts["two_prime_products"] += 1
        successors, remainder = divmod(g * u + 1, h)
        assert remainder == 0
        total = successors - u - 1
        disc = total**2 - 4 * u
        if disc <= 0 or total <= 0:
            continue
        root = isqrt(disc)
        if root**2 != disc or (total - root) % 2:
            continue
        d, e = (total - root) // 2, (total + root) // 2
        if c < d < e and fmpz(d).is_prime() and fmpz(e).is_prime():
            yield d, e


def solve_prefix(h, g, b, eligible, small_primes, counts):
    bounds = product_bounds(h, g, b)
    minimum = b
    if bounds is None or bounds[1] > 16 * h:
        # A common floor above (h+sqrt(h*g))/(g-h) gives a positive denominator.
        minimum = max(b + 1, (h + isqrt(h * g)) // (g - h) + 1025)
        bounds = product_bounds(h, g, minimum)
        assert bounds is not None
        counts["split_prefixes"] += 1
        if minimum > eligible[-1]:
            raise ArithmeticError("third-prime table too short")
        for k in range(bisect_right(eligible, b), bisect_left(eligible, minimum)):
            c = eligible[k]
            if h * (c + 1)**3 <= g * c**3:
                break
            h3, g3 = h * (c + 1), g * c
            if g3 <= h3 or gcd(h3, g3) != 1:
                continue
            counts["third_prime_prefixes"] += 1
            for d, e in prime_pairs(h3, g3, c, counts):
                yield c, d, e
    yield from prime_triples(h, g, minimum, bounds, small_primes, counts)


def self_check():
    # The second control has its solution two whole residue periods above zero.
    for h, g, b, tail in [(82_410_216, 95_843_891, 13, (17, 19, 23)),
                           (4148, 4469, 30, (31, 41, 53))]:
        assert tail in list(prime_triples(h, g, b, product_bounds(h, g, b), 1, Counter()))
        c, d, e = tail
        assert (d, e) in list(prime_pairs(h * (c + 1), g * c, c, Counter()))


def run(lower, upper):
    if not 350_000 <= lower < upper <= 528_308:
        raise ValueError("supported first-prime endpoints are 350000 through 528308")
    # Independent deterministic primality tests generate all usable first primes.
    eligible = [p for p in range(lower | 1, 1_000_000, 2)
                if gcd(p + 1, B) == 1 and fmpz(p).is_prime()]
    assert A * (lower + 1) * 1_000_001**4 <= B * lower * 1_000_000**4
    assert B * lower**2 > A * (lower + 1)**2
    small_primes = prod(p for p in range(2, 4096) if fmpz(p).is_prime())
    counts = Counter()
    for i, a in enumerate(eligible):
        if a >= upper or A * (a + 1)**5 <= B * a**5:
            break
        counts["first_primes"] += 1
        ha, ga = A * (a + 1), B * a
        for j in range(i + 1, len(eligible)):
            b = eligible[j]
            h, g = ha * (b + 1), ga * b
            if h * (b + 1)**3 <= g * b**3:
                break
            counts["prefix_pairs"] += 1
            if gcd(h, g) != 1:
                continue
            counts["coprime_pairs"] += 1
            for c, d, e in solve_prefix(h, g, b, eligible, small_primes, counts):
                assert a < b < c < d < e
                assert A * prod(p + 1 for p in (a,b,c,d,e)) == B * a*b*c*d*e + 1
                print("CANDIDATE", a, b, c, d, e, flush=True)
                counts["solutions"] += 1
    keys = ("first_primes", "prefix_pairs", "coprime_pairs", "three_prime_products",
            "factorizations", "split_prefixes", "third_prime_prefixes",
            "two_prime_products", "pair_factorizations", "solutions")
    print("range", lower, upper, *(f"{k}={counts[k]}" for k in keys), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lower", type=int, help="inclusive")
    parser.add_argument("upper", type=int, help="exclusive")
    args = parser.parse_args()
    self_check()
    run(args.lower, args.upper)
