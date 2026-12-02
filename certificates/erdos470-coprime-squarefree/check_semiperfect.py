"""Check the coprime, odd, squarefree case through 23 distinct primes.

Run with Python 3.10 or newer. No external packages are needed.
All integer bounds are derived from the abundancy at the current prefix.
"""
from collections import Counter
from functools import cache
from math import gcd, isqrt, prod


@cache
def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def next_eligible(last, prefix):
    p = last + 2
    while not is_prime(p) or gcd(prefix, p + 1) != 1:
        p += 2
    return p


def candidates(remaining, primes=(), m=1, sigma=1, last=1):
    if remaining == 1:
        # sigma(m*q)-2*m*q = sigma(m) - (2*m-sigma(m))*q.
        q = next_eligible(last, m)
        while q * (2*m - sigma) < sigma:
            yield primes + (q,)
            q = next_eligible(q, m)
        return
    window = []
    end = last
    for _ in range(remaining):
        end = next_eligible(end, m)
        window.append(end)
    while sigma * prod(p+1 for p in window) > 2*m*prod(window):
        p = window.pop(0)
        prefix = m*p
        divisor_sum = sigma*(p+1)
        if divisor_sum < 2*prefix:
            yield from candidates(remaining-1, primes+(p,), prefix, divisor_sum, p)
        end = next_eligible(end, m)
        window.append(end)


@cache
def small_divisor_sums(primes):
    divisors = [1]
    limit = 50000
    for p in primes:
        divisors += [d*p for d in divisors if d*p <= limit]
    divisors.sort()
    reachable = [1]
    mask = (1 << (limit+1)) - 1
    for d in divisors:
        previous = reachable[-1]
        reachable.append((previous | (previous << d)) & mask)
    return divisors, reachable


def find_certificate(primes, excess):
    divisors, reachable = small_divisor_sums(primes[:8])
    for rotation in range(len(primes)):
        order = primes[rotation:] + primes[:rotation]
        available_orders = (order, order[::-1], primes, primes[::-1])
        selected = set()
        remainder = excess
        while remainder > 50000:
            best = 0
            for ordering in available_orders:
                d = 1
                for p in ordering:
                    if d*p <= remainder:
                        d *= p
                if d not in selected:
                    best = max(best,d)
            if best <= 50000:
                break
            remainder -= best
            selected.add(best)
        if remainder > 50000 or not ((reachable[-1] >> remainder) & 1):
            continue
        for i in reversed(range(len(divisors))):
            if not ((reachable[i] >> remainder) & 1):
                selected.add(divisors[i])
                remainder -= divisors[i]
        if remainder == 0:
            return selected
    raise ValueError(f"Unresolved candidate with primes {primes}")


def main():
    counts = Counter()
    for k in range(2,24):
        for primes in candidates(k):
            n = prod(primes)
            sigma = prod(p+1 for p in primes)
            excess = sigma - 2*n
            assert excess > 0 and gcd(n,sigma) == 1
            evidence = find_certificate(primes,excess)
            if sum(evidence) != excess or any(n%d or not 0<d<n for d in evidence):
                raise ValueError(f"Invalid divisor subset for {n}")
            counts[k] += 1
    assert counts == {22: 6, 23: 7715}
    print("All",sum(counts.values()),"divisor subsets verified.",dict(counts))


if __name__ == "__main__":
    main()
