"""Exact finite checks for the graph determinant, inverse, and integer radical powers."""
from fractions import Fraction as F
from itertools import product


def minor(matrix, row, column):
    return [[v for j, v in enumerate(source) if j != column]
            for i, source in enumerate(matrix) if i != row]


def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**j*x*determinant(minor(matrix, 0, j))
               for j, x in enumerate(matrix[0]))


graphs = [
    [(1, 1), (0, 0)],
    [(2, 2), (0, 0), (1, 1)],
    [(0, 3), (0, 2), (1, 3), (1, 2)],
    [(1, 3), (0, 2), (1, 3), (0, 2)],
    [(0, 4), (0, 2), (1, 3), (1, 4), (2, 3)],
]
for rows in graphs:
    t = len(rows)
    assert all(sum(row.count(i) for row in rows) == 2 for i in range(t))
    assert all(min(rows[i]) < i for i in range(1, t))
    M = [[2*int(i == j) - rows[i].count(j) for j in range(1,t)]
         for i in range(1,t)]
    delta = determinant(M)
    adj = [[(-1)**(i+j)*determinant(minor(M,j,i)) for j in range(t-1)]
           for i in range(t-1)]
    count = 0
    for parents in product(*rows[1:]):
        def reaches_zero(i):
            for _ in range(t):
                if i == 0:
                    return True
                i = parents[i-1]
            return False
        count += all(reaches_zero(i) for i in range(1,t))
    assert delta == count and 1 <= delta <= 2**(t-1)
    assert min(min(row) for row in adj) >= 0
    bound = (t-1)*2**(t-2)
    inverse_norm = max(F(sum(row),delta) for row in adj)
    assert inverse_norm <= bound
    # Raising the defining monomial equations to det(M) gives integer powers.
    coeff = [3+2*i for i in range(t-1)]
    powers = [1]
    for row in adj:
        v = 1
        for k, e in zip(coeff, row):
            v *= k**e
        powers.append(v)
    assert all(powers[i]**2 == coeff[i-1]**delta*powers[rows[i][0]]*powers[rows[i][1]]
               for i in range(1,t))
    print("vertices",t,"directed spanning choices",delta,"inverse row norm",inverse_norm)
