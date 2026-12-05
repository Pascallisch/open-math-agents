"""Two genuinely semiperfect progression products with actual omitted divisors."""

from itertools import combinations
from math import gcd, isqrt, prod


def primes(limit):
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, isqrt(n)+1))]


def squarefree_divisors(factors):
    return sorted(prod(row) for k in range(len(factors)+1) for row in combinations(factors, k))


def strict_crossing(factors):
    C, S = prod(factors), prod(p+1 for p in factors)
    assert S > 2*C
    assert all(S//(p+1) < 2*(C//p) for p in factors)
    return C, S, S-2*C


def certificate(C, E, divisors):
    assert len(divisors) == len(set(divisors))
    assert all(0 < d < C and C % d == 0 for d in divisors)
    assert sum(divisors) == E


def small_witnesses(coins, limit):
    choices = {0: ()}
    for coin in coins:
        for x, support in list(choices.items()):
            if x+coin <= limit and x+coin not in choices:
                choices[x+coin] = support + (coin,)
    return choices


def modulus_four():
    ps = [3, 7, 11, 19, 23, 31, 43, 47, 59]
    assert all(p in primes(59) and p % 4 == 3 for p in ps)
    C, S, E = strict_crossing(ps)
    omitted = [1134168387, 7760683, 234577, 2773, 3363, 4371]
    certificate(C, E, omitted)
    square_sigma = prod(p*p+p+1 for p in ps)
    assert (C*C % 4, square_sigma % 4) == (1, 1)
    assert (C*C % 8, square_sigma % 8) == (1, 5)
    print(f'mod 4: C={C}, sigma(C)={S}, E={E}, proper omission={omitted}')
    print('C² and σ(C²) mod 4 = (1,1), mod 8 = (1,5).')


def modulus_three():
    ps = [p for p in primes(647) if p % 3 == 2 and p > 2]
    assert len(ps) == 60 and ps[0] == 5 and ps[-1] == 647
    C, S, E = strict_crossing(ps)
    H = prod(ps[:5])
    seed = squarefree_divisors(ps[:5])[:-1]
    bits = 1
    for d in seed:
        bits |= bits << d
    seed_sum = sum(seed)
    low_mask = (1 << (1 + seed_sum//2)) - 1
    frontier = ((~bits) & low_mask).bit_length()
    assert (H, seed_sum, frontier) == (623645, 309475, 238)
    width = seed_sum - 2*frontier + 1
    assert ((bits >> frontier) & ((1 << width)-1)).bit_count() == width

    running, scale, layers = E, 1, []
    for p in reversed(ps[5:]):
        y = (running - frontier)//p
        x = running-p*y
        layers.append((scale, x))
        scale *= p
        running = y
    assert (min(x for _, x in layers), max(x for _, x in layers), running) == (241, 841, 1217)
    layers.append((scale, running))
    assert sum(a*x for a, x in layers) == E
    witnesses = small_witnesses(seed, max(x for _, x in layers))
    omitted = [a*d for a, x in layers for d in witnesses[x]]
    certificate(C, E, omitted)
    square_sigma = prod(p*p+p+1 for p in ps)
    assert (C*C % 3, square_sigma % 3) == (1, 1)

    weird = 9272
    proper = [d for d in range(1, weird) if weird % d == 0]
    weird_excess = sum(proper)-weird
    bits = 1
    for d in proper:
        if d <= weird_excess:
            bits |= bits << d
    assert weird_excess == 56 and not ((bits >> weird_excess) & 1)
    assert gcd(C, weird) == 1
    assert (weird*C*C) % 3 == weird % 3
    assert ((sum(proper)+weird)*square_sigma) % 3 == (sum(proper)+weird) % 3
    print(f'mod 3: {len(ps)} primes from {min(ps)} to {max(ps)}, C={C}, E={E}')
    print(f'Proper H center [{frontier},{seed_sum-frontier}], mixed digits 241..841, '
          f'last digit={running}, {len(omitted)} distinct actual omitted divisors.')
    print('C² and σ(C²) mod 3 = (1,1). The genuine even weird 9272 is coprime to C.')


if __name__ == '__main__':
    modulus_four()
    modulus_three()
