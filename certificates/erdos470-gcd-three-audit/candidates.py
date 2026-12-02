"""Enumerate Duet's finite domain independently via upper abundancy envelopes."""
from math import gcd, isqrt

LIMIT = 10**10
PMAX = 3000
primes = [n for n in range(5, PMAX, 2)
          if all(n % d for d in range(3, isqrt(n) + 1, 2))]

def possible(n, sigma, start):
    # Greedily insert the smallest unused primes. This maximizes both
    # feasible factor count and abundancy among all allowed extensions.
    for i in range(start, len(primes)):
        p = primes[i]
        if n*p > LIMIT:
            break
        n *= p
        sigma *= p+1
        if sigma > 2*n:
            return True
    return False

def candidates(n=3, sigma=4, factors=(3,), start=0):
    for i in range(start, len(primes)):
        if not possible(n, sigma, i):
            break
        p = primes[i]
        nn, ss = n*p, sigma*(p+1)
        if gcd(nn, ss) not in (1, 3):
            continue
        if ss > 2*nn:
            # Deleting the largest prime leaves the most abundant proper
            # prime-deletion divisor. All are deficient iff this one is.
            if sigma < 2*n and gcd(nn, ss) == 3:
                yield factors+(p,)
        elif ss < 2*nn:
            yield from candidates(nn, ss, factors+(p,), i+1)

if __name__ == '__main__':
    from collections import Counter
    from math import prod
    rows=list(candidates())
    assert len(rows) == len(set(rows))
    print(len(rows), Counter(map(len, rows)))
    print('range', min(map(prod,rows)), max(map(prod,rows)))
