"""Independent finite controls for Duet C11, without a range census."""
from itertools import product
from math import prod

cases = (
    ({3:3,5:1,7:1}, (3,5), 30, 2, True),
    ({3:2,5:2,7:1}, (5,7), 74, 4, True),
    ({3:1,5:1,7:1,11:1,127:1}, (3,127), 1542, 2, False),
    ({3:4,5:2,13:1,367:1}, (3,367), 2602, 4, False),
)


def divisors(factors):
    return [prod(v) for v in product(*(tuple(p**i for i in range(h+1)) for p,h in factors.items()))]


def attainable(coins, target):
    sums = 1
    mask = (1 << (target+1))-1
    for c in coins:
        if c <= target:
            sums = (sums | sums << c) & mask
    return bool(sums >> target)


for factors, omitted, E, j, expect_two_rows in cases:
    copies = divisors(factors)
    N = max(copies)
    assert sum(copies)-2*N == E and E > 0
    assert all(sum(d for d in copies if (N//p) % d == 0) < 2*(N//p) for p in factors)
    assert {p for p,a in factors.items() if (E-2) % p**a} == set(omitted)
    R = prod(p**a for p,a in factors.items() if p not in omitted)
    assert E == 2+2*j*R and 1 <= j < min(p**factors[p] for p in omitted)
    assert j%2 == int(sum(copies)%4 == 2)
    rows = divisors({p:factors[p] for p in omitted})
    assert attainable([d for d in rows+[R*d for d in rows] if d<N], E) == expect_two_rows
    assert attainable([d for d in copies if d<N], E)
    print(N,E,j,'two rows' if expect_two_rows else 'requires additional rows')
