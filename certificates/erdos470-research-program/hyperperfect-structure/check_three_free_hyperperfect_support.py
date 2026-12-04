#!/usr/bin/env python3
"""Exact maximum squarefree index of 55 self-repulsive primes 1 modulo 3."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


def is_prime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))


pool = tuple(p for p in range(7, 4096, 6) if is_prime(p))
assert len(pool) >= 200
values = {p: F(p+1,p) for p in pool}


def conflict(p, q):
    return (p+1) % q == 0 or (q+1) % p == 0


def maximum(k, omitted=()):
    candidates0=tuple(q for q in pool if q not in omitted)
    greedy = []
    for p in candidates0:
        if not any(conflict(p,q) for q in greedy):
            greedy.append(p)
            if len(greedy)==k:
                break
    assert len(greedy)==k
    best = prod(values[p] for p in greedy)
    best_set = tuple(greedy)
    branches = leaves = 0
    max_upper_prime = 0

    def visit(candidates, chosen, index):
        nonlocal best, best_set, branches, leaves, max_upper_prime
        need = k-len(chosen)
        assert len(candidates)>=need  # larger unlisted primes cannot improve this upper bound
        top = candidates[:need]
        if top:
            max_upper_prime=max(max_upper_prime,top[-1])
        upper=index*prod(values[p] for p in top)
        if upper<=best:
            leaves+=1
            return
        first=next((p for p,q in combinations(top,2) if conflict(p,q)),None)
        if first is None:
            assert not any(conflict(p,q) for p,q in combinations(chosen+top,2))
            best,best_set=upper,tuple(sorted(chosen+top))
            leaves+=1
            return
        branches+=1
        visit(tuple(q for q in candidates if q!=first and not conflict(first,q)),chosen+(first,),index*values[first])
        visit(tuple(q for q in candidates if q!=first),chosen,index)

    visit(candidates0,(),F(1))
    assert not any(conflict(p,q) for p,q in combinations(best_set,2))
    assert best==prod(F(p+1,p) for p in best_set)
    return best,best_set,branches,leaves,max_upper_prime


if __name__ == "__main__":
 for k in [55,56,57]:
    q, support, branches, leaves, cap = maximum(k)
    print('rank',k,'branches',branches,'leaves',leaves,'largest prime needed in upper',cap)
    print('floor index in trillionths',q.numerator*10**12//q.denominator)
    print('attaining support',*support)
    if k==55:
        assert q < F(1499999,1000000)
    else:
        assert q>F(3,2)
