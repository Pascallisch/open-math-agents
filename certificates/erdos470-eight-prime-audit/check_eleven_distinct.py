"""Bound the first tail prime of a 5-free eleven-factor odd weird number."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "erdos470-coprime-to-six"))
from check_distinct_range import prime_list

M, S = 49_766_871, 99_532_800
LOWER, UPPER = 220_000, 422_627
EXPECTED = {
    "first primes": 15_970,
    "eligible first primes": 9_704,
    "prime pairs": 76_160_598,
    "nearest odd values": 9_603_564,
    "stronger moduli": 19_204_106,
    "pair products": 2_026_774,
}


def second_prime_bound(p):
    """Bound q using W(1+1/q)^3 > 2Mp and q > p."""
    w = S * (p + 1)
    return (3*w + 4*w // p) // (2*M*p - w)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def check_roots(p, q, r, s):
    """Verify the equation and distinguish prime roots from integer roots."""
    assert p < q < r < s
    assert S*(p+1)*(q+1)*(r+1)*(s+1) == 2*M*p*q*r*s + 6
    prime_r, prime_s = is_prime(r), is_prime(s)
    print("Ordered integer roots", (p, q, r, s), "final primes", (prime_r, prime_s), flush=True)
    if prime_r and prime_s:
        raise AssertionError(("prime completion", p, q, r, s))


def check_pair(p, q, m, w, residue, modulus, counts):
    """Test the first possible r directly, then enumerate possible products rs."""
    d = 2*m*q - w
    assert d > 0
    first_r = w // d + 1
    if first_r > q and first_r % 2:
        counts["nearest odd values"] += 1
        s, rem = divmod(w*(first_r + 1) - 6, d*first_r - w)
        if not rem and s > first_r and s % 2:
            check_roots(p, q, first_r, s)

    h = max(q + 1, first_r + 1)
    low = h*h
    high = h*(w*(h + 1) - 6) // (d*h - w)
    if low > high:
        return
    # The switch only changes running time. Both moduli give necessary conditions.
    if high - low > 32*modulus:
        coefficient = m*q // 3
        modulus = 4*(w // 6)
        if gcd(coefficient, modulus) != 1:
            return
        residue = -pow(coefficient, -1, modulus) % modulus
        counts["stronger moduli"] += 1

    for product in range(low + (residue - low) % modulus, high + 1, modulus):
        counts["pair products"] += 1
        quotient, rem = divmod(2*m*q*product + 6, w)
        if rem:
            continue
        pair_sum = quotient - product - 1
        delta = pair_sum**2 - 4*product
        if pair_sum <= 0 or delta <= 0:
            continue
        root = isqrt(delta)
        if root**2 == delta and (pair_sum - root) % 2 == 0:
            r, s = (pair_sum - root) // 2, (pair_sum + root) // 2
            if h <= r < s and r % 2 and s % 2:
                check_roots(p, q, r, s)


def verify(lower, upper, pair_solver=check_pair):
    counts = Counter()
    primes = prime_list(upper)
    # q_bound decreases with p. All permitted second primes occur in this list.
    admissible = [q for q in prime_list(second_prime_bound(lower)) if gcd(M // 3, q + 1) == 1]
    for p in primes[bisect_right(primes, lower - 1):]:
        counts["first primes"] += 1
        m, total = M*p, S*(p + 1)
        if gcd(2*m, total) != 6:
            continue
        counts["eligible first primes"] += 1
        modulus = 8*(total // 6)
        residue = -pow(m // 3, -1, modulus) % modulus
        q_min = max(p, total // (2*m - total))
        choices = admissible[bisect_right(admissible, q_min):bisect_right(admissible, second_prime_bound(p))]

        # Compute residue/q modulo modulus for all q with one modular inversion.
        partial = [1]
        for q in choices:
            partial.append(partial[-1] * q % modulus)
        inverse = residue * pow(partial[-1], -1, modulus) % modulus
        for i in range(len(choices) - 1, -1, -1):
            q = choices[i]
            counts["prime pairs"] += 1
            pair_solver(p, q, m, total*(q + 1), inverse*partial[i] % modulus, modulus, counts)
            inverse = inverse*q % modulus
    return counts


def audit_top():
    """Independent direct enumeration of r, with no gcd or product sieving."""
    primes = [p for p in range(421_627, 430_000) if is_prime(p)]
    first_primes = pairs = tested = 0
    for p in primes:
        if p > UPPER:
            break
        first_primes += 1
        for q in primes[bisect_right(primes, p):]:
            if S*(p+1)*(q+1)**3 <= 2*M*p*q**3:
                break
            pairs += 1
            w = S*(p+1)*(q+1)
            d = 2*M*p*q - w
            assert d > 0
            low = max(q + 1, w // d + 1)
            high = (w + isqrt(w*w + d*(w - 6))) // d
            for r in range(low, high + 1):
                tested += 1
                s, rem = divmod(w*(r + 1) - 6, d*r - w)
                if not rem and s > r:
                    check_roots(p, q, r, s)
        else:
            raise AssertionError("q sieve ended before its abundance bound")
    assert (first_primes, pairs, tested) == (77, 3928, 2_762_669)
    return first_primes, pairs, tested


def size_bound():
    assert prime_list(LOWER)[-1] == 219_983
    bound = Fraction(942*105_667**4 + 6, S*105_667**4)
    x = Fraction(1, LOWER)
    assert bound / 4 < x < bound
    floor = int(27*M / (x*(bound - x)**3))
    assert floor == 2_484_043_978_303_689_506_294_379_799_019
    return floor


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lower", nargs="?", type=int, default=LOWER)
    parser.add_argument("upper", nargs="?", type=int, default=UPPER)
    args = parser.parse_args()
    if not LOWER <= args.lower <= args.upper <= UPPER:
        parser.error(f"choose an inclusive subinterval of [{LOWER}, {UPPER}]")

    counts = Counter()
    for lo in range(args.lower, args.upper + 1, 5000):
        hi = min(lo + 4999, args.upper)
        batch = verify(lo, hi)
        counts.update(batch)
        print(lo, hi, dict(batch), flush=True)
    print("Total", dict(counts), flush=True)
    if (args.lower, args.upper) == (LOWER, UPPER):
        assert counts == EXPECTED
        print("Independent audit (p, pairs, r)", audit_top())
        print("Floor of the strict lower bound on n", size_bound())
