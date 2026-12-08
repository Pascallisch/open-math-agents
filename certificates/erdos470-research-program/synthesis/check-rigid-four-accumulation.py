"""Check the finite mask algebra and the closed interval around slope 1/6."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def index_coefficients(offsets, heights):
    # Multiply the geometric prime-power indices through degree three.
    coefficients = [1, 0, 0, 0]
    for c, a in zip(offsets, heights):
        factor = [1, 1, -c + (a >= 2), c*c - 2*c*(a >= 2) + (a >= 3)]
        coefficients = [sum(factor[i]*coefficients[n-i] for i in range(n+1))
                        for n in range(4)]
    return coefficients[2:]


def limiting_integer(m, beta, theta):
    return F(m, 9)/(theta*(1+theta)) - 9*beta*theta**2/(1+theta)


shape_minima = []
mask_values = set()
for offsets in [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]:
    values = []
    for heights in product((1, 2, 3), repeat=3):
        k, h = index_coefficients(offsets, heights)
        values.append(3*h - k*k)
    shape_minima.append(min(values))
    mask_values.update(values)
assert shape_minima == [29, 26, 113, 110] and len(mask_values) == 42
center, radius = F(1, 6), F(1, 10000)
crossings = []
for m, beta in product(sorted(mask_values), (0, 1)):
    low = ceil(limiting_integer(m, beta, center + radius))
    high = floor(limiting_integer(m, beta, center - radius))
    for j in range(low, high+1):
        assert j == limiting_integer(m, beta, center)
        crossings.append((m, beta, j))
assert crossings
print('Shape minima:', shape_minima)
print('Distinct masks after reduction to m:', len(mask_values))
print('All integer crossings occur at 1/6:', crossings)
