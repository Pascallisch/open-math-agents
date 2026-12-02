"""Independent proper-divisor and width computation for the frozen 3^8*5^3 seed."""
from fractions import Fraction
from math import gcd

A = 3**8 * 5**3
proper = sorted(3**i * 5**j for i in range(9) for j in range(4))
assert proper.pop() == A and len(proper) == 35
proper_total = sum(proper)
sigma_A = proper_total + A

reachable = 1
partial = 0
gap = 1
for divisor in proper:
    gap = max(gap, divisor - partial)
    partial += divisor
    reachable |= reachable << divisor

half = proper_total // 2
unrepresented = (~reachable) & ((1 << (half + 1)) - 1)
margin = max(1, unrepresented.bit_length())
assert 2*margin <= proper_total and margin <= A
interval_size = proper_total - 2*margin + 1
center = (reachable >> margin) & ((1 << interval_size) - 1)
assert center.bit_count() == interval_size

total = proper_total
for p in (19, 83):
    assert p*gap <= total - 2*margin + 1
    total *= 1 + p
M = A*19*83
width = total - 2*margin + 1
G = gcd(2*M, sigma_A)
assert G*width >= 2*M*gap

residual_limit = Fraction(19,18)*Fraction(83,82)*Fraction(85,84)*Fraction(87,86)
assert residual_limit < 2
small_divisors = sorted(d*v for d in proper + [A] for v in (1,19,83,19*83) if d*v < margin)
small_sums = 1
for divisor in small_divisors:
    small_sums |= small_sums << divisor
assert all((small_sums >> e) & 1 for e in range(G, margin, G))

print('A, sigma(A), proper sum, exact central margin, ordering gap', A,sigma_A,proper_total,margin,gap)
print('lower four-prime M, lifted total, G, fifth-prime cap', M,total,G,width//gap)
print('left, right of scaled-width inequality', G*width,2*M*gap)
upper = Fraction(sigma_A,A)*Fraction(19,18)*Fraction(83,82)
assert upper == Fraction(201750341,100875375)
prime_limit = Fraction(4)/(2 - upper)
last = (prime_limit.numerator - 1)//prime_limit.denominator
assert last <= width//gap
print('four-prime limiting abundance', upper, 'unconditional fifth-prime upper', last)
