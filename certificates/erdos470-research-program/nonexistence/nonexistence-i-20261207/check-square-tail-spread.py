"""Exact small controls for the balanced graph and the independent quartic identity."""
from fractions import Fraction as F
from math import prod


def solve(matrix, rhs):
    table = [[F(x) for x in row] + [F(y)] for row, y in zip(matrix, rhs)]
    for i in range(len(table)):
        pivot = next(j for j in range(i, len(table)) if table[j][i])
        table[i], table[pivot] = table[pivot], table[i]
        divisor = table[i][i]
        table[i] = [x/divisor for x in table[i]]
        for j in range(len(table)):
            if i != j:
                factor = table[j][i]
                table[j] = [a-factor*b for a, b in zip(table[j], table[i])]
    return [row[-1] for row in table]


def audit(rows, b, gamma):
    n = len(rows)
    assert all(sum(row.count(i) for row in rows) == len(rows[i]) for i in range(n))
    assert b in rows[0] and gamma[0] == 1
    assert all(any(j < i for j in rows[i]) for i in range(1, n))
    matrix = [[(len(rows[i]) if i == j else 0)-rows[i].count(j)
               for j in range(1, n)] for i in range(1, n)]
    delta = [F(0), *solve(matrix, gamma[1:])]
    energy = sum((delta[i]-delta[j])**2 for i, row in enumerate(rows) for j in row)/2
    assert energy == sum(x*y for x, y in zip(gamma, delta))
    G = sum(gamma)
    second = energy + (G**2+sum(x*x for x in gamma))/2 - delta[b]*G
    assert second >= ((G-delta[b])**2+sum(x*x for x in gamma))/2 > 0

    # Multiply the Taylor polynomials of the local geometric sums independently.
    poly = [F(1), F(0), F(0)]
    for weight, shift, row in zip(gamma, delta, rows):
        assert len(row) >= 2
        series = [1, weight, weight*shift+weight**2]
        poly = [sum(poly[d-j]*series[j] for j in range(d+1)) for d in range(3)]
    assert poly[1] == G and poly[2]-delta[b]*poly[1] == second
    return second


tests = [
    ([(1,1), (0,0)], 1, [F(1), F(1,3)]),
    ([(2,2), (0,0), (1,1)], 2, [F(1), F(2,5), F(1,8)]),
    ([(2,2), (0,2,2), (0,1,1,1)], 2, [F(1), F(4,7), F(3,10)]),
    ([(0,3), (0,2), (1,3), (1,2)], 0, [F(1), F(3,5), F(2,7), F(1,4)]),
]
for rows, b, gamma in tests:
    print("heights", [len(r) for r in rows], "B index", b, "positive coefficient", audit(rows,b,gamma))

primes = (3,13,61)
index = prod(F(r*r+r+1, r*r) for r in primes)
assert index == F(97,61)
print("genuine small reduced denominator", index)
phi = lambda n: n*n+n+1
a, b = 7, 67
c = next(n for n in range(b+1, b+1+3*b*b) if n%3 == 1 and phi(n)%(b*b) == 0)
k, rem1 = divmod(phi(b), a*a)
j, rem2 = divmod(phi(c), b*b)
assert rem1 == rem2 == 0
assert (k*a*(2*c+1))**2 == k*phi(b)*(4*j*b*b-3)
assert 16*j*j+12*j+9 > 0
print("two consecutive squared edges, without a closing edge", a,b,c,k,j)
