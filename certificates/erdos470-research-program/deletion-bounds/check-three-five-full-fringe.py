"""Exact true-core and abstract last-prime checks for three-five-full-fringe.md."""

from bisect import bisect_right
from itertools import accumulate, combinations, product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def proper_coins(factors):
    values = [1]
    for p, e in factors:
        values = [x * p**j for x in values for j in range(e + 1)]
    return sorted(values)[:-1]


def bits(coins):
    result = 1
    for x in coins:
        result |= result << x
    return result


def present(values, n):
    return n >= 0 and bool((values >> n) & 1)


F = {2, 7, 11, 22}
seed = [(3, 3), (5, 2)]
base = 675
seed_coins = proper_coins(seed)
old_sum = sum(seed_coins)
A = bits(seed_coins)
assert old_sum == 565 and {i for i in range(old_sum + 1) if not present(A, i)} == F | {old_sum - f for f in F}

good_primes = []
boundary = []
for p in range(7, 590, 2):
    if not prime(p):
        continue
    coins = proper_coins(seed + [(p, 1)])
    new_sum = sum(coins)
    new = bits(coins)
    low_holes = {f for f in F if not present(new, f)}
    missing = (new ^ ((1 << (new_sum + 1)) - 1)).bit_count()
    profile = missing == 2 * len(low_holes)
    if p <= old_sum - 45:
        assert profile
        good_primes.append(p)
    if p >= 509:
        first_hole = None if profile else next(x for x in range(23, new_sum - 22) if not present(new, x))
        boundary.append((p, first_hole))
print('True H=675 full proper profile for every one of', len(good_primes), 'eligible primes from', good_primes[0], 'to', good_primes[-1])
print('Actual boundary (prime, first internal hole):', boundary)

for extra in [[(17, 2)], [(19, 2)], [(7, 1), (263, 1)], [(13, 1), (389, 1)]]:
    coins = proper_coins(seed + extra)
    new = bits(coins)
    holes = {f for f in F if not present(new, f)}
    assert (new ^ ((1 << (sum(coins) + 1)) - 1)).bit_count() == 2 * len(holes)
print('True repeated-power and two-prime proper profiles:', [[p**e for p, e in extra] for extra in [[(17, 2)], [(19, 2)], [(7, 1), (263, 1)], [(13, 1), (389, 1)]]])

# A genuine positive excess when the full proper set is used.
coins = proper_coins(seed + [(11, 1)])
N = 675 * 11
assert sum(coins) - N == 30 == 27 + 3 and {3, 27} <= set(coins)
print('Genuine semiperfect control:', N, 'with omitted sum 30=27+3.')

# Check the least cases, including both truncated valuation axes, directly.
for a, b in product(range(3, 48), range(2, 26)):
    H = 3**a * 5**b
    S = (3**(a + 1) - 1) // 2 * ((5**(b + 1) - 1) // 4)
    G = gcd(H, S)
    assert H > G * (2 * G + 45)
    if G > 1:
        assert S % 2 == 0
    assert G <= 15 * (a + 1) * (b + 1) // 8
for j in (1, 2, 3):
    a, b = 4 * 5**j - 1, 2 * 3**j - 1
    H = 3**a * 5**b
    S = (3**(a + 1) - 1) // 2 * ((5**(b + 1) - 1) // 4)
    G = gcd(H, S)
    assert G == 15**(j + 1) and H > 1000 * G * (2 * G + 45)
    print('Exact core j, a, b, gcd, required prime count, floor:', j, a, b, G, G + 1, S - H - 45)

eligible = [r for r in range(1, 4621) if gcd(r, 2310) == 1]
sums = [0, *accumulate(eligible)]
smallest_total, largest_last = 10**20, 0
for start in range(2310):
    first = bisect_right(eligible, start)
    smallest_total = min(smallest_total, sums[first + 225] - sums[first] - 225 * start)
    largest_last = max(largest_last, eligible[first + 224] - start)
assert (smallest_total, largest_last) == (119543, 1100)
print('All 2310 starting residues: minimum total offset, maximum final offset:', smallest_total, largest_last)

# Exact arithmetic model for ALL unscaled proper sums under the proved fringe.
# W in this model has a prescribed deficiency. It is not an alleged odd
# almost-perfect or deficiency-two input. Test all symmetric allowable fringes
# in which 2 is missing, including the case 22 is already represented.
checks = 0
forms = set()
for W, d in [(675, 2), (2025, 1), (6075, 2), (11025, 1)]:
    s = W - d
    for p in range(s - 44, 2 * W // d + 1):
        if not prime(p):
            continue
        E = 2 * W - d * (p + 1)
        if E <= 0:
            continue
        for m in range(4):
            for other in combinations([7, 11, 22], m):
                missing = {2, *other}
                missing |= {s - f for f in tuple(missing)}

                def proper(x):
                    return 0 <= x <= s and x not in missing

                def full(x):
                    return proper(x) or proper(x - W)

                represented = any(proper(y) and full(E - p * y) for y in range(E // p + 1))
                rare = d == 1 and (p == W + 2 or (22 in missing and p in (W + 22, 2 * W - 23))) or d == 2 and p == W - 2
                assert (not represented) == rare
                if rare and d == 1:
                    assert not any(full(k * p) for k in range(1, (s + W) // p + 1))
                    forms.add(('deficiency 1', 'W+2' if p == W + 2 else 'W+22' if p == W + 22 else '2W−23'))
                if rare and d == 2:
                    assert E * p + (s + W) == W + 3 * p
                    forms.add(('deficiency 2', 'W−2'))
                checks += 1
print('Model first-crossing/fringe comparisons:', checks, 'detected forms:', sorted(forms))

# The no-hole-at-distance-two argument directly on sorted bucket offsets.
logs = 0
for low in [set(c) for size in range(5) for c in combinations(F, size)]:
    allowed = [i for i in range(old_sum + 1) if i not in low and old_sum - i not in low]
    for p in range((base + 1) // 2, old_sum - 44):
        offsets = sorted({p * j + top for j in allowed for top in (0, base)})
        assert max(y - x for x, y in zip(offsets, offsets[1:])) <= p
        logs += 1
print('All', logs, 'independent two-bucket offset checks passed.')
