"""Build the two Aurifeuillean factors exactly for small primes in the progression."""
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_order import character, verify_prime


def check_prime(ell):
    assert ell % 264 == 197 and verify_prime(ell)
    n = ell - 1
    powers = [0] * (n + 1)
    for j in range(1, n + 1):
        if j % 2 == 0:
            powers[j] = -1
        else:
            powers[j] = 1 if pow(j, n // 2, ell) == 1 else -1
    # Newton sums for the roots (a/ell)*zeta^a. Odd coefficients
    # carry a formal factor sqrt(ell); record the integer part only.
    coeff = [1]
    for i in range(1, n + 1):
        total = sum(coeff[i-j]*powers[j]*(ell if j % 2 and (i-j) % 2 else 1)
                    for j in range(1, i+1))
        value, rem = divmod(-total, i)
        assert rem == 0
        coeff.append(value)
    c = sum(coeff[j]*ell**((n-j)//2) for j in range(0, n+1, 2))
    ld = sum(coeff[j]*ell**((n-j+1)//2) for j in range(1, n+1, 2))
    left, right = c + ld, c - ld
    assert min(left, right) > 0 and left*right == (ell**ell-1)//(ell-1)
    assert gcd(left, right) == 1 and left % 4 == right % 4 == 3
    assert left % 33 == right % 33 == 32
    assert sorted([left % 8, right % 8]) == [3, 7]
    assert character(left % 132) == character(right % 132) == -1
    print(ell, "factor bits", left.bit_length(), right.bit_length(),
          "residues mod 132", left % 132, right % 132)


if __name__ == '__main__':
    for prime in [197, 461]:
        check_prime(prime)
