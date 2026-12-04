"""Upper bounds on σ(t)/t for the squarefree t in two prescribed witness equations."""

from fractions import Fraction
from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def valuation(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def bounds(v, sigma_v, least, ell, budget):
    primes = [p for p in range(least, 600) if is_prime(p)]
    initial, tail = primes[:18], primes[18:]
    weights = [Fraction(p+1, p) for p in initial]
    best = {0: Fraction(1)}

    def choose(start, selected, value, spent):
        k = len(selected)
        best[k] = max(best.get(k, 0), value)
        for i in range(start, len(initial)):
            p = initial[i]
            new_spent = spent + valuation(p+1, ell)
            if new_spent <= budget and all((p+1) % r for r in selected):
                choose(i+1, selected+(p,), value*weights[i], new_spent)

    choose(0, (), Fraction(1), 0)
    for k in range(1, 40):
        upper = max(value * prod((Fraction(p+1, p) for p in tail[:k-j]), start=Fraction(1))
                    for j, value in best.items() if j <= k)
        least_t = max(v*(2*v+1)+v+1, prod(primes[:k]))
        lower = Fraction(2*v*(least_t-v), sigma_v*least_t)
        print(v, k, upper, lower, 'excluded' if upper < lower else 'open')
        if upper >= lower:
            return k
    raise AssertionError('ceiling needs to be extended')


if __name__ == '__main__':
    for params in [(5, 6, 7, 5, 1), (9, 13, 19, 3, 2)]:
        first = bounds(*params)
        print('first_unexcluded', params[0], first)
