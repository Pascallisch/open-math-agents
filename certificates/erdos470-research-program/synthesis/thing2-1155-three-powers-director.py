"""Director reconstruction of Thing 2's 385*T - 384*sigma(T) = 1 search."""
from fractions import Fraction
from functools import lru_cache
from math import prod
from collections import Counter
from sympy import primerange, isprime


@lru_cache(maxsize=100_000)
def power_sum(p, exponent):
    return (p**(exponent + 1) - 1) // (p - 1)


def range_data(bases, cells):
    """A negative cell -e means all heights >= e. Positive cells are fixed."""
    size = prod(p**abs(cell) for p, cell in zip(bases, cells))
    sigma = prod(power_sum(p, abs(cell)) for p, cell in zip(bases, cells))
    upper = Fraction(1)
    for p, cell in zip(bases, cells):
        upper *= Fraction(p, p-1) if cell < 0 else Fraction(power_sum(p, cell), p**cell)
    return size, sigma, upper


def split(bases, cells):
    # Split the widest relative prime-power tail first. Each split is disjoint.
    i = min((i for i, h in enumerate(cells) if h < 0),
            key=lambda i: bases[i]**(1-cells[i]))
    for value in (-cells[i], cells[i]-1):
        yield cells[:i] + (value,) + cells[i+1:]


def primes_for_last_base(p, q):
    stack = [(-1, -1)]
    while stack:
        cells = stack.pop()
        size, sigma, upper = range_data((p, q), cells)
        defect = 385*size - 384*sigma
        if defect <= 0:
            continue
        lower_r = max(q+1, (384*sigma)//defect+1)
        gap = 385 - 384*upper
        if gap > 0:
            # r < S/F + 1 + 1/F <= upper terminal ratio + 2.
            upper_r = int(384*upper/gap) + 2
            if upper_r - lower_r <= 64:
                for r in range(lower_r | 1, upper_r+1, 2):
                    if isprime(r):
                        yield r
                continue
        assert any(cell < 0 for cell in cells)
        stack.extend(split((p,q), cells))


def one_free_height(bases, cells):
    """Clear the geometric denominator to solve for the last power directly."""
    i = next(i for i, h in enumerate(cells) if h < 0)
    p = bases[i]
    other = [(q,h) for j,(q,h) in enumerate(zip(bases,cells)) if j != i]
    size = prod(q**h for q,h in other)
    sigma = prod(power_sum(q,h) for q,h in other)
    coeff = 385*size*(p-1) - 384*sigma*p
    rhs = p-1 - 384*sigma
    if coeff == 0:
        assert rhs != 0  # Otherwise p = 385*size is composite.
        return False
    power, rem = divmod(rhs, coeff)
    if rem or power < p**(-cells[i]):
        return False
    while power % p == 0:
        power //= p
    return power == 1


def has_solution(bases):
    stack = [(-1,) * len(bases)]
    while stack:
        cells = stack.pop()
        if sum(h < 0 for h in cells) == 1:
            if one_free_height(bases, cells):
                return True
            continue
        size, sigma, upper = range_data(bases, cells)
        if 384*sigma+1 > 385*size:
            # Strict because 384*sigma >= 385*size for integers.
            continue
        if 384*upper + Fraction(1,size) < 385:
            continue
        stack.extend(split(bases, cells))
    return False


# The known two-prime seed exercises both successful exact-power directions.
assert 385*547*1291 - 384*548*1292 == 1
assert has_solution((547, 1291))
assert one_free_height((547, 1291), (-1, 1))
assert one_free_height((547, 1291), (1, -1))
assert not one_free_height((547, 1291), (1, -2))

assert Fraction(1201,1200)**3 < Fraction(385,384)-Fraction(1,384*1201**3)
assert Fraction(389,388)*Fraction(100001,100000)**2 < Fraction(385,384)-Fraction(1,384*389*100001**2)
primes = list(primerange(385,100001))
counts = Counter()
hits = []
for i,p in enumerate(primes):
    if p >= 1201:
        break
    for q in primes[i+1:]:
        # Saturate all three heights, replacing r by q to overestimate I(T).
        floor_size = p*q*q
        if 384*floor_size**2 < (385*floor_size-1)*(p-1)*(q-1)**2:
            break  # The upper ratio decreases and the required lower ratio increases with q.
        if 384*(p+1)*(q+1) >= 385*p*q:
            continue
        counts['prefix pairs'] += 1
        for r in sorted(set(primes_for_last_base(p,q))):
            counts['distinct supports'] += 1
            if has_solution((p,q,r)):
                hits.append((p,q,r))
print(dict(counts), 'hits', hits)
assert not hits
