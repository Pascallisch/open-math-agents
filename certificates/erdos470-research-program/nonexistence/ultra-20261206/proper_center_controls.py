"""Direct digit-set and physical-divisor controls for the proper-center extension."""
from itertools import product
from escaped_lattice_controls import add_digits, divisors, sigma_power, verify_interval


for a, d, p, q, u, v in [
    (7, 2, 11, 13, 2, 3),
    (17, 3, 19, 23, 2, 2),
    (17, 3, 19, 23, 3, 1),
]:
    S, s = 2 * a - d, a - d
    D = (*range(s + 1), *range(a, S + 1))
    assert S * p * q > 2 * a * (p - 1) * (q - 1)
    bits = 1
    for i, j in product(range(u + 1), range(v + 1)):
        digits = range(s + 1) if (i, j) == (u, v) else D
        bits = add_digits(bits, digits, p ** i * q ** j)
    proper_sum = S * sigma_power(p, u) * sigma_power(q, v) - a * p ** u * q ** v
    assert bits.bit_length() == proper_sum + 1
    verify_interval(bits, q, proper_sum - q)
    print("direct full proper center:", a, d, p, q, u, v, q, proper_sum - q)

A, h, p, q, r = 315, 3, 107, 4001, 5003
B = A * p * q
N = B * r
factors = {3: 2, 5: 1, 7: 1, p: 1, q: 1, r: 1}
all_divisors = divisors(factors)
def sigma_of_divisor(n):
    return sum(z for z in all_divisors if n % z == 0)
s_B = (sigma_of_divisor(B) - B) // h
e = (sigma_of_divisor(N) - 2 * N) // h
cutoff = (s_B - 2 * q + 1) // q
deficiencies = [2 * (N // t) - sigma_of_divisor(N // t) for t in factors]
assert all(d > 0 for d in deficiencies)
assert (s_B, e, cutoff) == (44949693, 82186302, 11232)
assert B == 134853705 and N == 674673086115
assert r <= cutoff and e > s_B
print("three-prime strict primitive example:", B, N, s_B, e, cutoff, deficiencies)
