"""Optimize support size and product for odd abundant numbers coprime to 30 and sigma."""

from math import gcd, isqrt, prod


def prime_table(limit):
    return [p for p in range(7, limit, 2)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def conflict_graph(primes):
    graph = [0] * len(primes)
    for j, q in enumerate(primes):
        for i, p in enumerate(primes[:j]):
            if (q + 1) % p == 0:
                graph[i] |= 1 << j
                graph[j] |= 1 << i
    return graph


def first_abundant_prefix(primes, allowed, odd_exponents):
    numerator = denominator = radical = 1
    remaining = allowed
    factors = []
    while numerator <= 2 * denominator:
        bit = remaining & -remaining
        if not bit:
            raise ArithmeticError("increase the table to cover this relaxation")
        remaining ^= bit
        p = primes[bit.bit_length() - 1]
        factors.append(p)
        radical *= p
        numerator *= p if odd_exponents else p + 1
        denominator *= p - 1 if odd_exponents else p
    return allowed ^ remaining, radical, factors


def highest_degree_vertex(prefix, graph):
    best = None
    degree = 0
    remaining = prefix
    while remaining:
        bit = remaining & -remaining
        remaining ^= bit
        i = bit.bit_length() - 1
        neighbors = (prefix & graph[i]).bit_count()
        if neighbors > degree:
            best, degree = i, neighbors
    return best


def search(primes, graph, odd_exponents):
    pending = [(1 << len(primes)) - 1]
    least_count = least_radical = None
    best_factors = []
    nodes = highest_prime = 0
    while pending:
        allowed = pending.pop()
        nodes += 1
        prefix, radical, factors = first_abundant_prefix(primes, allowed, odd_exponents)
        highest_prime = max(highest_prime, factors[-1])
        if (least_count is not None and len(factors) >= least_count
                and radical >= least_radical):
            continue
        vertex = highest_degree_vertex(prefix, graph)
        if vertex is None:
            if least_radical is None or radical < least_radical:
                least_radical, best_factors = radical, factors
            if least_count is None or len(factors) < least_count:
                least_count = len(factors)
        else:
            pending.append(allowed & ~(1 << vertex))
            pending.append(allowed & ~graph[vertex])
    assert least_count == len(best_factors)
    assert least_radical == prod(best_factors)
    return least_count, least_radical, best_factors, nodes, highest_prime


def sigma_power(p, exponent):
    return (p**(exponent + 1) - 1) // (p - 1)


def actual_example(radical, primes, odd_exponents):
    exponents = []
    for p in primes:
        a = 3 if odd_exponents else 1
        while gcd(sigma_power(p, a), radical) != 1:
            a += 2
        exponents.append(a)
    n = prod(p**a for p, a in zip(primes, exponents))
    sigma = prod(sigma_power(p, a) for p, a in zip(primes, exponents))
    assert gcd(n, 30 * sigma) == 1 and sigma > 2 * n
    assert sigma != 2 * n + 10
    return exponents, len(str(n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    primes = prime_table(3000)
    graph = conflict_graph(primes)
    for odd in (False, True):
        count, radical, factors, nodes, largest = search(primes, graph, odd)
        exponents, digits = actual_example(radical, factors, odd)
        print("Odd exponents" if odd else "Squarefree")
        print("Minimum distinct primes", count, "minimum radical", radical)
        print("Factors", factors)
        print("Exponents", exponents, "digits of abundant example", digits)
        print("Visited regions", nodes, "largest prime used in bound", largest)
