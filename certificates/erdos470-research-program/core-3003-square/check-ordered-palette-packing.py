"""Exact endpoint tests and independent small checks for ordered-palette-packing.md."""

from fractions import Fraction
from itertools import combinations
from math import comb, exp, pi, sqrt

V = 3003**2
Y = 2 * (V - 819 - 13)
n = 549830
d = Fraction(818, V**3)
ratio_excess = d / (1 - d)
lower_bounds = (
    Fraction(Y, Y - 1),
    Fraction(Y, Y - 1) ** 2 / Fraction(V + 1, V),
    1 + Fraction(2, Y**2),
)
for lower_bound in lower_bounds:
    assert lower_bound > 1 + ratio_excess
print('Floors of ratio-excess multipliers:', [(r - 1) // ratio_excess for r in lower_bounds])

constants = []
for k in range(410, 819):
    loss = k * (k - 1) / (2 * (n - k + 1))
    assert loss < 0.61
    probability_bound = sqrt(3 * pi / 2) / sqrt(k * (n**2 - 1)) + 1 / (n * (k - 1))
    constants.append(probability_bound * exp(loss) * n * sqrt(k))
assert max(constants) < 4.2
print('Maximum numerical constant in Gaussian bound:', max(constants))


def matching_covers_level(tuples, next_level, size):
    """Construct the upward matching using augmenting paths."""
    targets = {}

    def augment(current, seen):
        for pos, i in enumerate(current):
            nxt = current[:pos] + (i + 1,) + current[pos + 1 :]
            if i + 1 >= size or nxt not in next_level or nxt in seen:
                continue
            seen.add(nxt)
            if nxt not in targets or augment(targets[nxt], seen):
                targets[nxt] = current
                return True
        return False

    return all(augment(current, set()) for current in tuples)


verified = 0
for size in range(2, 15):
    for k in range(1, size):
        levels = [set() for _ in range(k * (size - k) + 1)]
        for indices in combinations(range(size), k):
            rank = sum(indices) - k * (k - 1) // 2
            levels[rank].add(indices)
        assert sum(map(len, levels)) == comb(size, k)
        assert len(levels[(len(levels) - 1) // 2]) == max(map(len, levels))
        for rank in range(len(levels) // 2):
            assert matching_covers_level(levels[rank], levels[rank + 1], size)
        verified += 1
print('All upward matchings through the middle verified for', verified, 'small rectangles.')
