# Controls for the square-branch search: odd N = 3^a * m^2 (3,5 not dividing m unless allow5) with sigma(N) - 2N = E, 1 <= E <= 40.
import sys
from sympy import factorint, divisor_sigma
MMAX = int(sys.argv[1])
for a in (1, 2, 3):
    for m in range(1, MMAX+1, 2):
        if m % 3 == 0: continue
        N = 3**a * m*m
        e = int(divisor_sigma(N)) - 2*N
        if 1 <= e <= 100000: print(a, e, N, dict(factorint(N)), 'five' if m % 5 == 0 else '')
