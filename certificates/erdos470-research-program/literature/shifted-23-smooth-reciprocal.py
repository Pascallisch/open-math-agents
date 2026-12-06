"""Exact upper bound for 3-free odd squarefree N with sigma(N) 3-smooth."""
from fractions import Fraction

A, B = 48, 32
survivors = []
for a in range(1, A + 1):
    for b in range(B + 1):
        p = (1 << a) * 3**b - 1
        if p >= 5 and pow(2, p - 1, p) == 1:
            survivors.append(p)  # primes pass; retained composites only raise the bound
U = min(1 << (A + 1), 2 * 3**(B + 1))
tail = Fraction(U, U - 1) * (
    Fraction(3, 2**(A + 1)) + Fraction(2**A - 1, 2**(A + 1) * 3**B)
)
product = Fraction(1)
for p in survivors:
    product *= Fraction(p + 1, p)
assert len(survivors) == 152
assert tail < 1
assert product / (1 - tail) < Fraction(93123, 50000)
print('finite survivors:', len(survivors))
print('tail < 6/10^15:', tail < Fraction(6, 10**15))
print('global product < 93123/50000 < 2: verified')
