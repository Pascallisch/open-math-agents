"""Small remaining output primes when every repeated input block is a square."""
from fractions import Fraction
from math import isqrt, prod

def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))

for ell in [7, 13, 19, 31, 37, 43]:
    bases = set()
    for j in range(1, 4):
        for epsilon in [0, 1]:
            value = 3**epsilon * ell**j
            delta = 4*value-3
            root = isqrt(delta)
            base = (root-1)//2
            if root*root == delta and base%2 and prime(base):
                assert base*base+base+1 == value
                bases.add(base)
    upper_index = Fraction(6,5) * Fraction(ell**2,ell**2-8) * prod(Fraction(p*p+p+1,p*p) for p in bases)
    print('L',ell,'small square bases',sorted(bases),'total upper bound',upper_index)
    assert upper_index < 2
