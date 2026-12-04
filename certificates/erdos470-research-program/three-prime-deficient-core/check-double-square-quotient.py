"""Independent finite complement of the director's double-square proof."""
count = 0
solutions = []
for p in range(2, 36):
    q = p + 1
    while (q - p) * (q + 1) < p * p * (p + 1):
        square = (p * q)**2
        proper = (p * p + p + 1) * (q * q + q + 1) - square
        quotient, remainder = divmod(square - 1, proper)
        if remainder == 0 and quotient + 1 < p:
            solutions.append((p, q, quotient))
        count += 1
        q += 1
print('all integer base pairs in the exact finite complement', count)
print('integral residual solutions', solutions)
assert not solutions
