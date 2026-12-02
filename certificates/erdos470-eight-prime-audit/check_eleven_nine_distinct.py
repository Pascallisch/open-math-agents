"""Exclude an odd weird number with eleven total and exactly nine distinct prime factors."""

from collections import Counter
from functools import lru_cache, partial
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_no7 import eligible_excess, profile_limits, terminal
from check_nine_blocks import nextprime, profile
from check_ten_compositions import compositions, visit


@lru_cache(65536)
def block_values(blocks):
    if not blocks:
        return 1, 1
    m, sigma = block_values(blocks[:-1])
    p, a = blocks[-1]
    return m * p**a, sigma * sum(p**i for i in range(a + 1))


@lru_cache(65536)
def inherited_profile(blocks):
    """Use the full-block interleaving lemma when it preserves the existing profile."""
    if len(blocks) >= 5:
        old = inherited_profile(blocks[:-1])
        if old is not None:
            margin, gap, hits = old
            m, sigma = block_values(blocks[:-1])
            width = sigma - m - 2*margin + 1
            p, _ = blocks[-1]
            if (gap + 1)*width >= gap*m and p <= min(width, (m + width) // gap):
                if p >= margin:
                    return old
                # The old hits include all divisors of the old prefix. Additional
                # low divisors can occur only when p is below the inherited margin.
                low_divisors = [1]
                for prime, exponent in blocks:
                    if prime >= margin:
                        break
                    low_divisors = [v * prime**j for v in low_divisors for j in range(exponent + 1)
                                    if v * prime**j < margin]
                hits = 1
                for v in low_divisors:
                    hits |= hits << v
                return margin, gap, hits
    return profile(blocks)


@lru_cache(65536)
def has_small_prime(n, largest):
    if n <= 1:
        return False
    return n <= largest or any(n % j == 0 for j in range(2, min(largest, isqrt(n)) + 1))


@lru_cache(65536)
def profile_for(blocks, m, sigma, remaining):
    result = inherited_profile(blocks)
    if result is None:
        return None
    margin, gap, hits = result
    common = gcd(sigma, 2*m)
    last = blocks[-1][0]
    for e in range(common, margin, common):
        if not eligible_excess(e) or (hits >> e) & 1:
            continue
        if not has_small_prime(gcd(e // common, sigma // common), last):
            return profile_limits(blocks, m, sigma, remaining, nextprime(last), divisor_profile=inherited_profile)
    width = sigma - m - 2*margin + 1
    cap = min(width, (m + width) // gap) if (gap + 1)*width >= gap*m else 0
    return margin, gap, width, cap


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stats = Counter()
    patterns = 0
    for a in range(1, 4):
        for b in range(1, 5-a):
            blocks = ((3, 1), (5, a), (7, b))
            m, sigma = block_values(blocks)
            assert sigma < 2*m
            for exponents in compositions(10 - a - b):
                if len(exponents) != 6:
                    continue
                counts = Counter()
                visit(blocks, m, sigma, exponents, counts, profile_for=profile_for,
                      divisor_profile=inherited_profile, eligible=eligible_excess,
                      terminal=partial(terminal, divisor_profile=inherited_profile))
                stats.update(counts)
                patterns += 1
                print(a, b, exponents, dict(counts), flush=True)
    assert patterns == 36
    print("Verified", patterns, "seed and multiplicity pairs", dict(sorted(stats.items())), flush=True)


if __name__ == "__main__":
    verify()
