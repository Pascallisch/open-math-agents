"""Construct proper-divisor subsets for the actual abundancy controls."""
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from minimum import conflict_graph, prime_table, search, sigma_power


def certificate(primes, exponents):
    n = prod(p**a for p, a in zip(primes, exponents))
    sigma = prod(sigma_power(p, a) for p, a in zip(primes, exponents))
    excess = sigma - 2 * n
    assert excess > 0
    seed = [1]
    for p in primes[:10]:
        seed += [d * p for d in seed]
    tail = primes[10:] + [p for p, a in zip(primes, exponents) for _ in range(a - 1)]
    available = set(seed)
    multiplier = 1
    for q in tail:
        multiplier *= q
        available.update(d * multiplier for d in seed)
    available.discard(n)

    limit = 2_000_000
    mask = (1 << (limit + 1)) - 1
    bits, history = 1, []
    for d in sorted(x for x in available if x <= limit):
        history.append((d, bits))
        bits |= (bits << d) & mask
    goal, subset = excess, []
    for d in sorted((x for x in available if x > limit), reverse=True):
        residual = goal - d
        if residual < 0 or (residual < limit and not (bits >> residual) & 1):
            continue
        subset.append(d)
        goal = residual
        if goal <= limit:
            break
    assert goal <= limit and (bits >> goal) & 1
    for d, previous in reversed(history):
        if goal >= d and (previous >> (goal - d)) & 1:
            subset.append(d)
            goal -= d
    assert goal == 0 and sum(subset) == excess
    assert len(set(subset)) == len(subset)
    assert all(0 < d < n and n % d == 0 for d in subset)
    return len(str(n)), subset


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    table = prime_table(3000)
    graph = conflict_graph(table)
    squarefree = search(table, graph, False)[2]
    odd = search(table, graph, True)[2]
    short = [3, 3, 13, 3, 25, 5, 3, 13, 3, 3, 3, 3] + [1] * 26
    for ps, powers in [(squarefree, [1] * 61), (odd, short)]:
        digits, subset = certificate(ps, powers)
        print(digits, "digits;", len(subset), "distinct proper divisors sum to the excess.")
        if "--list" in sys.argv:
            print(*sorted(subset), sep="\n")
