"""Check exact orders and all even exponent classes for explicit sieve primes."""
from math import isqrt


def residues(prime, base, order, excess=2):
    assert 2 <= base < prime
    assert all(prime % t for t in range(2, isqrt(prime) + 1))
    assert order >= 2 and order & (order - 1) == 0
    assert pow(base, order, prime) == 1 and pow(base, order // 2, prime) != 1
    geometric_sum = 0
    power = 1
    values = []
    for length in range(order):
        if length % 2 == 0:
            value = 2 * (geometric_sum - excess * base) % prime
            assert pow(value, (prime - 1) // 2, prime) == prime - 1
            values.append(value)
        geometric_sum = (geometric_sum + power) % prime
        power = power * base % prime
    assert geometric_sum == 0 and power == 1
    return values


if __name__ == '__main__':
    for control in [(17, 7, 16), (17, 11, 16), (524257, 184702, 32),
                    (433, 168, 16, 22), (89, 52, 8)]:
        print(control, residues(*control))
