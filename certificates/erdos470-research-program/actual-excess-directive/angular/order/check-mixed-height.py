"""Exact finite controls for the denominator theorem and the first residue obstruction."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def geometric(p, h):
    return sum(p**j for j in range(h + 1))


def primes_between(lo, hi):
    return [p for p in range(lo, hi + 1) if p > 1 and
            all(p % d for d in range(2, isqrt(p) + 1))]


def audit(bases, heights):
    rows = [geometric(p, h) for p, h in zip(bases, heights)]
    quotients = rows.copy()
    edges = [[] for p in bases]
    indegree = Counter()
    for target, h in zip(bases, heights):
        for i in range(len(bases)):
            while indegree[target] < h and quotients[i] % target == 0:
                assert bases[i] != target
                edges[i].append(target)
                indegree[target] += 1
                quotients[i] //= target
    R = prod(p**h for p, h in zip(bases, heights))
    B = Fraction(prod(rows), R).denominator
    deficits = [h - indegree[p] for p, h in zip(bases, heights)]
    k = sum(deficits)
    assert B == prod(p**b for p, b in zip(bases, deficits))
    costs = [h - len(row) for h, row in zip(heights, edges)]
    assert min(costs) >= 0 and sum(costs) == k
    marked = {p for p, h, b, u in zip(bases, heights, costs, quotients)
              if b > 0 or u != 1 or (h == 4 and indegree[p] == 0)}
    for p, h, row in zip(bases, heights, edges):
        assert all((s - 1) % (h + 1) == 0 for s in row)
        if h == 4 and p not in marked:
            assert marked.intersection(row)
    assert len(marked) <= 4*k and 2*len(bases) <= 105*k and R <= B**245
    return sum(indegree.values())


def live_residues(heights, modulus):
    # Retain all residues that could both receive an edge and supply a whole clean row.
    # Each h+1 in this small control is prime.
    types = {(h, a) for h in heights for a in range(modulus) if gcd(a, modulus) == 1
             and gcd(geometric(a, h), modulus) == 1}
    history = [len(types)]
    while types:
        viable = set()
        incoming = set()
        for h, a in types:
            eligible = {v for _, v in types if (v - 1) % (h + 1) == 0}
            powers = {1}
            for _ in range(h - 1):
                powers = {x*y % modulus for x in powers for y in eligible}
            targets = {s for s in eligible
                       if geometric(a, h)*pow(s, -1, modulus) % modulus in powers}
            if targets:
                viable.add((h, a))
                incoming.update(targets)
        following = {(h, a) for h, a in viable if a in incoming}
        if following == types:
            break
        types = following
        history.append(len(types))
    return history


def main():
    counts = Counter()
    largest_cancellation = 0
    for lo in (83, 167):
        candidates = primes_between(lo, 2*lo)
        plans = ((base, h) for n in range(1, 4) for base in combinations(candidates, n)
                 for h in product((2, 4), repeat=n))
        full = ((tuple(candidates), tuple(2 if (i + phase) % 2 == 0 else 4
                                          for i in range(len(candidates)))) for phase in (0, 1))
        for batch in (plans, full):
            for base, heights in batch:
                used = audit(base, heights)
                counts['controls'] += 1
                counts['cross_supply'] += bool(used)
                largest_cancellation = max(largest_cancellation, used)
    assert counts['cross_supply'] and largest_cancellation > 1
    assert 16**4 < 3**11 and 105*4*7 == 2*6*245
    assert live_residues((2, 4), 15) == [10, 1, 0]
    six = [8]*6
    four = [16, 19]
    for a in six:
        assert geometric(a, 2) % 21 == prod(four) % 21 and all((s-1) % 3 == 0 for s in four)
    for a in four:
        assert geometric(a, 6) % 21 == prod(six) % 21 and all((s-1) % 7 == 0 for s in six)
    print(f"dyadic controls {counts['controls']}, with internal supplies {counts['cross_supply']}, maximum canceled occurrences {largest_cancellation}")
    print('height 2/4 modulo 15, viable type counts 10, 1, 0')
    print('height 2/6 modulo 21, balanced eight-vertex formal control passed')


if __name__ == '__main__':
    main()
