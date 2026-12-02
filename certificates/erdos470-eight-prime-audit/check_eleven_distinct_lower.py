"""Extend the squarefree four-tail search in the 5-free eleven-factor case."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import sys

from flint import fmpz

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_distinct import M, S, check_pair, check_roots, prime_list, verify


MINIMUM, EXTENSION, LOWER, UPPER = 160_000, 188_000, 190_000, 219_999
EXPECTED = {
    "first primes": 2448,
    "eligible first primes": 1517,
    "prime pairs": 31_100_282,
    "pair products": 9_890_412,
    "stronger moduli": 15_043_376,
    "nearest odd values": 7_518_296,
    "split pairs": 660_931,
    "direct odd values": 34_645_338,
    "split products": 17_403_986,
    "factored pairs": 15_987,
    "positive divisors": 233_376,
}

EXTENSION_COUNTS = {
    "first primes": 168,
    "eligible first primes": 103,
    "prime pairs": 2_312_158,
    "pair products": 847_805,
    "stronger moduli": 1_109_248,
    "nearest odd values": 554_788,
    "split pairs": 65_354,
    "direct odd values": 3_640_390,
    "split products": 1_828_319,
    "factored pairs": 1_763,
    "positive divisors": 25_272,
}

COUNTS_180000 = {
    "first primes": 660,
    "eligible first primes": 398,
    "prime pairs": 9_224_574,
    "pair products": 3_529_197,
    "stronger moduli": 4_422_391,
    "nearest odd values": 2_209_533,
    "split pairs": 268_427,
    "direct odd values": 15_064_103,
    "split products": 7_565_467,
    "factored pairs": 7_282,
    "positive divisors": 104_072,
}

COUNTS_170000 = {
    "first primes": 845,
    "eligible first primes": 522,
    "prime pairs": 12_947_242,
    "pair products": 5_340_032,
    "stronger moduli": 6_186_850,
    "nearest odd values": 3_088_573,
    "split pairs": 403_834,
    "direct odd values": 22_555_822,
    "split products": 11_328_594,
    "factored pairs": 10_712,
    "positive divisors": 155_560,
}

COUNTS_160000 = {
    "first primes": 814,
    "eligible first primes": 500,
    "prime pairs": 13_567_046,
    "pair products": 6_288_893,
    "stronger moduli": 6_446_672,
    "nearest odd values": 3_222_783,
    "split pairs": 464_035,
    "direct odd values": 25_753_463,
    "split products": 12_934_205,
    "factored pairs": 12_348,
    "positive divisors": 183_460,
}

INTERVAL_CHECKS = {
    (LOWER, UPPER): (EXPECTED, 189_997, 3_443_351_686_308_830_287_559_532_925_531),
    (EXTENSION, LOWER - 1): (EXTENSION_COUNTS, 187_987, 3_547_047_522_453_823_300_421_583_987_608),
    (180_000, EXTENSION - 1): (COUNTS_180000, 179_999, 4_050_349_507_619_948_594_711_002_669_257),
    (170_000, 179_999): (COUNTS_170000, 169_991, 4_970_794_271_541_042_861_461_308_830_643),
    (MINIMUM, 169_999): (COUNTS_160000, 159_937, 6_486_730_485_476_421_139_121_977_615_090),
}


def divisor_pairs(q, b, d, counts):
    """Solve (dr-b)(ds-b) = b(b+d)-d by verified prime factorization."""
    target = b*(b + d) - d
    factors = fmpz(target).factor()
    assert all(prime.is_prime() and exponent > 0 for prime, exponent in factors)
    assert prod(int(prime)**exponent for prime, exponent in factors) == target
    divisors = [1]
    for prime, exponent in factors:
        divisors = [x*int(prime)**i for i in range(exponent + 1) for x in divisors]
    counts["factored pairs"] += 1
    counts["positive divisors"] += len(divisors)
    for x in divisors:
        if x*x >= target or (x + b) % d:
            continue
        r = (x + b) // d
        s, rem = divmod(target // x + b, d)
        if not rem and q < r < s and r % 2 and s % 2:
            yield r, s


def check_lower_pair(p, q, m, w, residue, modulus, counts):
    """Use direct division near the pole or factor if the required span is large."""
    d = (2*m*q - w) // 6
    b = w // 6
    assert d > 0
    near = b // d
    width = near // isqrt(d)
    if width <= 10:
        check_pair(p, q, m, w, residue, modulus, counts)
        return
    if gcd(b, d) != 1:
        return
    if width > 2500:
        for r, s in divisor_pairs(q, b, d, counts):
            check_roots(p, q, r, s)
        return
    counts["split pairs"] += 1
    # Direct division near b/d narrows the remaining progression of possible products.
    low_r = max(q, near) + 1
    h = low_r + width
    odd_values = range(low_r | 1, h, 2)
    counts["direct odd values"] += len(odd_values)
    for r in odd_values:
        s, rem = divmod(b*(r+1) - 1, d*r - b)
        if not rem and s > r and s % 2:
            check_roots(p, q, r, s)
    low = h*h
    high = h*(b*(h+1) - 1) // (d*h - b)
    modulus = 4*b
    if low > high:
        return
    residue = -pow(b + d, -1, modulus) % modulus
    for u in range(low + (residue - low) % modulus, high + 1, modulus):
        counts["split products"] += 1
        pair_sum, rem = divmod(d*u + 1, b)
        assert rem == 0
        pair_sum -= 1
        delta = pair_sum*pair_sum - 4*u
        if delta <= 0:
            continue
        root = isqrt(delta)
        if root*root == delta and (pair_sum-root) % 2 == 0:
            r, s = (pair_sum-root)//2, (pair_sum+root)//2
            if h <= r < s and r % 2 and s % 2:
                check_roots(p, q, r, s)


def remaining_maximum():
    """Count admissible first primes below the completed intervals."""
    primes = [p for p in prime_list(MINIMUM - 1) if p >= 105_667]
    eligible = [p for p in primes if gcd(p + 1, M // 3) == 1]
    assert len(primes) == 4604 and len(eligible) == 2821
    assert primes[-1] == 159_979 and eligible[-1] == 159_937
    print("Remaining first primes, eligible first primes, largest eligible",
          len(primes), len(eligible), eligible[-1])
    return eligible[-1]


def check_size_bound(cutoff, largest_prime, expected_floor):
    assert prime_list(cutoff)[-1] == largest_prime
    bound = Fraction(942*105_667**4 + 6, S*105_667**4)
    x = Fraction(1, cutoff)
    assert bound / 4 < x < bound
    floor = int(27*M / (x*(bound - x)**3))
    assert floor == expected_floor
    print("Floor of the strict lower bound on n", floor)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lower", nargs="?", type=int, default=LOWER)
    parser.add_argument("upper", nargs="?", type=int, default=UPPER)
    args = parser.parse_args()
    if not MINIMUM <= args.lower <= args.upper <= UPPER:
        parser.error(f"choose an inclusive subinterval of [{MINIMUM}, {UPPER}]")
    # For 85rs+1=62(r+1)(s+1), the ordered odd roots above 3 are 5 and 7.
    assert list(divisor_pairs(3, 62, 23, Counter())) == [(5, 7)]
    total = Counter()
    for hi in range(args.upper, args.lower - 1, -1000):
        lo = max(args.lower, hi - 999)
        batch = verify(lo, hi, check_lower_pair)
        total.update(batch)
        print(lo, hi, dict(batch), flush=True)
    print("Total", dict(total), flush=True)
    reference = INTERVAL_CHECKS.get((args.lower, args.upper))
    if reference is not None:
        expected, last_prime, floor = reference
        assert total == expected
        bound = remaining_maximum() if args.lower == MINIMUM else args.lower
        check_size_bound(bound, last_prime, floor)
