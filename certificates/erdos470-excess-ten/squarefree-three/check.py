"""Exact interval and factor-count exclusions for odd squarefree weird 3m at excess 10."""
from math import gcd, isqrt
import sys

PRIMES = [q for q in range(13, 20_000, 6)
          if all(q % d for d in range(2, isqrt(q) + 1))]
ALL = (1 << len(PRIMES)) - 1
NEIGHBORS = [0] * len(PRIMES)
for j, q in enumerate(PRIMES):
    for i, p in enumerate(PRIMES[:j]):
        if (q + 1) % p == 0:
            NEIGHBORS[i] |= 1 << j
            NEIGHBORS[j] |= 1 << i


def relax(allowed, check_size, odd_powers):
    """Return the smallest-prime prefix needing a split, or 0 if the region closes."""
    rest = allowed
    numerator = denominator = radical = 1
    count = 0
    size_limit = 10**411 if odd_powers else 10**572
    count_limit = 136 if odd_powers else 180
    while rest:
        bit = rest & -rest
        rest ^= bit
        p = PRIMES[bit.bit_length()-1]
        radical *= p
        numerator *= p if odd_powers else p+1
        denominator *= p-1 if odd_powers else p
        count += 1
        if check_size:
            if 3*radical >= size_limit:
                return 0
            if (odd_powers or count % 2 == 0) and 2*numerator > 3*denominator:
                return allowed ^ rest
        elif count == count_limit:
            return 0 if 2*numerator <= 3*denominator else allowed ^ rest
    raise ArithmeticError("prime table exhausted before a certified bound")


def audit(check_size, odd_powers):
    pending = [ALL]
    nodes = leaves = 0
    while pending:
        allowed = pending.pop()
        nodes += 1
        prefix = relax(allowed, check_size, odd_powers)
        if not prefix:
            leaves += 1
            continue
        for i in range(prefix.bit_length()):
            if (prefix & (1 << i)) and (prefix & NEIGHBORS[i]):
                # Either p is absent, or all its neighbors are absent.
                pending.append(allowed & ~(1 << i))
                pending.append(allowed & ~NEIGHBORS[i])
                break
        else:
            raise ArithmeticError("compatible support beats the proposed bound")
    assert nodes == 2*leaves - 1
    print("size" if check_size else "count", "nodes", nodes, "leaves", leaves)


def relaxed_control():
    chosen = []
    m, sigma = 1, 1
    for p in PRIMES:
        if gcd(m, p + 1) == 1 and gcd(p, sigma) == 1:
            chosen.append(p)
            m *= p
            sigma *= p + 1
            if len(chosen) % 2 == 0 and 2*sigma > 3*m:
                break
    assert len(chosen) == 182 and gcd(m, sigma) == 1
    assert 10**572 < 3*m < 10**573 and 2*sigma != 3*m + 5
    print("relaxed control:", len(chosen), "cofactor primes,", len(str(3*m)), "digits")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    odd_powers = sys.argv[1:] == ["--odd-powers"]
    if sys.argv[1:] and not odd_powers:
        raise SystemExit("Optional argument: --odd-powers")
    audit(False, odd_powers)
    audit(True, odd_powers)
    if not odd_powers:
        relaxed_control()
