"""Exclude four distinct new primes with 2,800,000 <= p < 3,100,000."""

from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_distinct_range import M, S, cube_root, prime_list, product_tree


def narrow_pairs(p, m, sigma, primes, residue, modulus, counts):
    """Check the first integer above the pole and all later r by the product rs."""
    # Batch inversion gives residue/q modulo modulus for each q, using a single
    # modular inverse. Every q exceeds p+1 and all prime divisors of S/10.
    partial = [1]
    for q in primes:
        partial.append(partial[-1] * q % modulus)
    suffix = residue * pow(partial[-1], -1, modulus) % modulus
    near_count = products = 0
    for i in range(len(primes) - 1, -1, -1):
        q = primes[i]
        first = suffix * partial[i] % modulus
        suffix = suffix * q % modulus
        w = sigma * (q + 1)
        d = 2 * m * q - w
        assert d > 0
        near = w // d + 1
        if near > q and near % 2:
            v, remainder = divmod(w * (near + 1) - 10, d * near - w)
            assert remainder or v <= near or v % 2 == 0, (p, q, near, v)
            near_count += 1

        h = max(q + 1, near + 1)
        low = h * h
        high = h * (w * (h + 1) - 10) // (d * h - w)
        if first < low:
            first += (low - first + modulus - 1) // modulus * modulus
        for u in range(first, high + 1, modulus):
            products += 1
            k, remainder = divmod(2 * m * q * u + 10, w)
            if remainder:
                continue
            pair_sum = k - u - 1
            delta = pair_sum**2 - 4 * u
            if delta >= 0:
                root = isqrt(delta)
                if root**2 == delta:
                    assert (pair_sum - root) % 2 or not 2 * h <= pair_sum - root < pair_sum + root, (p, q, u)
    counts['narrow_pairs'] += len(primes)
    counts['near_odd'] += near_count
    counts['pair_products'] += products


def far_products(rows, counts):
    """Check all possible first primes q dividing a surviving product qrs."""
    if not rows:
        return
    lower = min(bound for _, bound, _ in rows)
    ceiling = cube_root(max(t for _, _, t in rows))
    allowed = [q for q in prime_list(ceiling) if q >= lower and gcd(M // 5, q + 1) == 1]
    target = product_tree(t for _, _, t in rows)
    shared = []
    for i in range(0, len(allowed), 256):
        block = allowed[i:i + 256]
        overlap = gcd(target, prod(block))
        if overlap > 1:
            shared.extend(q for q in block if overlap % q == 0)
    all_shared = product_tree(shared)
    for p, bound, t in rows:
        common = gcd(t, all_shared)
        if common == 1:
            continue
        for q in shared[bisect_left(shared, bound):bisect_right(shared, cube_root(t))]:
            if common % q == 0:
                counts['far_first_factors'] += 1
                assert (2 * M * p * t + 10) % (S * (p + 1) * (q + 1)) != 0, (p, q, t)


def verify(lower, upper):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    small = prod(prime_list(200))
    params = []
    counts = Counter()
    for p in prime_list(upper):
        if p < lower:
            continue
        counts['primes'] += 1
        m, sigma = M * p, S * (p + 1)
        if gcd(2 * m, sigma) != 10:
            continue
        counts['gcd10'] += 1
        deficit = 2 * m - sigma
        threshold = (sigma + isqrt(2 * m * sigma)) // deficit + 1
        bound = max(p + 1, threshold + 8192)
        params.append((p, m, sigma, bound))
    if not params:
        return counts
    limit = max(bound for _, _, _, bound in params)
    allowed = [q for q in prime_list(limit) if q > lower and gcd(M // 5, q + 1) == 1]
    rows = []
    for p, m, sigma, bound in params:
        modulus = 8 * (sigma // 10)
        residue = -pow(2 * m // 10, -1, modulus) % modulus
        lo = max(p + 1, sigma // (2 * m - sigma) + 1)
        primes = allowed[bisect_left(allowed, lo):bisect_left(allowed, bound)]
        narrow_pairs(p, m, sigma, primes, residue, modulus, counts)
        h = 2 * m * bound**2 - sigma * (bound + 1)**2
        assert h > 0
        low = bound**3
        high = bound**2 * (sigma * (bound + 1)**2 - 10) // h
        first = low + (residue - low) % modulus
        for t in range(first, high + 1, modulus):
            counts['far_products'] += 1
            if gcd(small, t) == 1:
                rows.append((p, bound, t))
    far_products(rows, counts)
    return counts


def verify_size_bound():
    cutoff = 2_800_000
    deficit = 2 * M - S
    assert 0 < (deficit + 10) * cutoff - S and (deficit + 10) * cutoff < 4 * S
    numerator = 27 * M * cutoff**4 * S**3
    denominator = ((deficit + 10) * cutoff - S)**3
    assert numerator // denominator == 41166020453199360385911721857674853465533


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('lower', nargs='?', type=int, default=2800000)
    parser.add_argument('upper', nargs='?', type=int, default=3099999)
    args = parser.parse_args()
    verify_size_bound()
    for lo in range(args.lower, args.upper + 1, 50000):
        hi = min(lo + 49999, args.upper)
        print('Verified', lo, hi, dict(verify(lo, hi)), flush=True)
