"""Two finite-size searches for squarefree sigma(n)=2n+10 with gcd(n,30)=1."""

from collections import Counter
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from minimum import conflict_graph, prime_table, search


def last_factor(m, s, bound, excess):
    """Return even composite hits conservatively, to make every negative result exact."""
    if s >= 2 * m:
        return None
    q, remainder = divmod(s - excess, 2 * m - s)
    if (not remainder and q >= 7 and m * q <= bound and gcd(q, m) == 1
            and gcd(m * q, s * (q + 1)) == 1):
        return q
    return None


def tail_allowed(m, s, count, least, greatest, excess):
    """A completion product T satisfies 2mT = -E modulo 2^count * s."""
    modulus = s << count
    common = gcd(2 * m, modulus)
    if excess % common:
        return False
    step = modulus // common
    residue = -(excess // common) * pow(2 * m // common, -1, step) % step
    return least + (residue - least) % step <= greatest


def variable_width(bound):
    primes = prime_table(5000)
    graph = conflict_graph(primes)
    todo = [(1, 1, (1 << len(primes)) - 1)]
    counts = Counter()
    while todo:
        m, s, allowed = todo.pop()
        counts["visited"] += 1
        if s == 2 * m + 10:
            raise ArithmeticError(("candidate", m))
        if s >= 2 * m:
            continue
        if (q := last_factor(m, s, bound, 10)) is not None:
            raise ArithmeticError(("inspect integer last factor", m, q))
        projected, optimistic, rest, count = m, s, allowed, 0
        while count < 2 or optimistic <= 2 * projected:
            bit = rest & -rest
            if not bit:
                raise ArithmeticError("increase the prime table")
            rest ^= bit
            p = primes[bit.bit_length() - 1]
            count += 1
            projected *= p
            if projected > bound:
                break
            optimistic *= p + 1
        if projected > bound or not tail_allowed(m, s, count, projected // m, bound // m, 10):
            continue
        bit = allowed & -allowed
        i = bit.bit_length() - 1
        p, rest = primes[i], allowed ^ bit
        todo.append((m, s, rest))
        todo.append((m * p, s * (p + 1), rest & ~graph[i]))
    return counts["visited"]


def fixed_width(bound):
    primes = prime_table(10_001)
    counts = Counter()

    def visit(m, s, remaining, available):
        counts["nodes"] += 1
        if remaining == 1:
            if (q := last_factor(m, s, bound, 10)) is not None:
                raise ArithmeticError(("inspect integer last factor", m, q))
            return
        # Construct the product progression separately for the fixed width.
        modulus = (1 << remaining) * s
        common = gcd(2 * m, modulus)
        if 10 % common:
            return
        step = modulus // common
        residue = -(10 // common) * pow(2 * m // common, -1, step) % step
        for i, p in enumerate(available):
            window = available[i:i + remaining]
            if len(window) < remaining:
                raise ArithmeticError("increase the prime table")
            least = prod(window)
            if least + (residue - least) % step > bound // m:
                return
            if s * prod(q + 1 for q in window) <= 2 * m * least:
                return
            if s * (p + 1) < 2 * m * p:
                following = [q for q in available[i+1:] if (q + 1) % p]
                visit(m * p, s * (p + 1), remaining - 1, following)
        raise ArithmeticError("increase the prime table")

    for width in range(2, len(primes)):
        least = prod(primes[:width])
        if least > bound:
            return counts["nodes"]
        if prod(p + 1 for p in primes[:width]) > 2 * least:
            visit(1, 1, width, primes)
    raise ArithmeticError("increase the table to bound all widths")


def controls():
    primes = prime_table(3000)
    _, n, support, _, _ = search(primes, conflict_graph(primes), False)
    sigma = prod(p + 1 for p in support)
    excess = sigma - 2 * n
    assert excess > 0
    for i, p in enumerate(support):
        assert last_factor(n // p, sigma // (p + 1), n, excess) == p
        for q in support[:i]:
            m, s = n // (p * q), sigma // ((p + 1) * (q + 1))
            assert tail_allowed(m, s, 2, p * q, p * q, excess)
    print("Recovered 61 final factors and 1830 exact two-factor products.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    controls()
    for power in map(int, sys.argv[1:]):
        bound = 10**power
        print(power, "variable-width nodes", variable_width(bound), flush=True)
        print(power, "fixed-width nodes", fixed_width(bound), flush=True)
