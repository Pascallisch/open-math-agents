"""Exclude 11-free eleven-factor numbers with 3, 5, 7 once and one square."""

from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_eight_distinct import eleven_factor_profile
from check_eleven_no7 import eligible_excess, terminal
from check_nine_blocks import nextprime
from check_ten_compositions import possible, visit


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    seed = ((3, 1), (5, 1), (7, 1))
    m, sigma = 105, 192
    distinct_remaining = 7
    # Abundance implies (2m - sigma)*p < 2hm for h distinct new primes.
    upper = (2 * distinct_remaining * m - 1) // (2*m - sigma)
    counts = Counter()

    def limits(blocks, value, divisor_sum, remaining):
        counts["prefix profiles requested"] += 1
        return eleven_factor_profile(blocks, value, divisor_sum, remaining)

    for square_position in range(distinct_remaining):
        exponents = tuple(2 if i == square_position else 1 for i in range(distinct_remaining))
        assert sum(exponents) == 8
        # Omitting 11 forces the first new prime to be at least 13.
        p = 13
        while p <= upper:
            counts["first prime and exponent lists"] += 1
            if possible(m, sigma, exponents, p):
                a = exponents[0]
                prefix = m * p**a
                prefix_sigma = sigma * sum(p**k for k in range(a + 1))
                if prefix_sigma < 2*prefix:
                    counts["deficient starts within abundance bound"] += 1
                    visit(seed + ((p, a),), prefix, prefix_sigma, exponents[1:], counts,
                          profile_for=limits, eligible=eligible_excess, terminal=terminal)
            p = nextprime(p)
    assert counts["first prime and exponent lists"] == 119
    assert counts["deficient starts within abundance bound"] == 112
    print("Verified all seven possible positions of the square", dict(sorted(counts.items())))


if __name__ == "__main__":
    verify()
