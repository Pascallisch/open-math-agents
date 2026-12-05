from fractions import Fraction
from math import prod

def saturation(primes):
    return prod(Fraction(p,p-1) for p in primes)

def check_corner(primes, exponents):
    n = prod(p**a for p,a in zip(primes,exponents))
    sigma = prod((p**(a+1)-1)//(p-1) for p,a in zip(primes,exponents))
    return 64*sigma-77*n

target = Fraction(77,64)
assert saturation([13,17]) < target
assert saturation([13,19,23]) < target
assert saturation([13,17,29]) < target
assert check_corner([13,17,19],[1,2,1]) == 4949
s = saturation([13,17,23])
bounds = [64*s*(1-Fraction(1,p**(a+1)))-77 for p,a in [(13,2),(17,2),(23,1)]]
assert bounds == [Fraction(-37,1859),Fraction(-5,9537),Fraction(-3,23)]
assert check_corner([13,17,23],[3,3,2]) == 29711087
print('Both three-prime supports excluded at all exponents.')
